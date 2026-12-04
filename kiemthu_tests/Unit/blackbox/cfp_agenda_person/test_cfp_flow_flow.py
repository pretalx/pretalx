import pytest

from pretalx.cfp.flow.base import BaseCfPStep
from pretalx.cfp.flow.flow import CfPFlow
from tests.factories import EventFactory


class _CustomStep(BaseCfPStep):
    identifier = "mystep"
    label = "My Step"
    priority = 25

    def is_completed(self, request):
        return True


class _DupInfoStep(BaseCfPStep):
    identifier = "info"
    label = "Dup Info"
    priority = 10

    def is_completed(self, request):
        return True


def _plugin_response(mocker, response):
    # giả lập plugin trả lời tín hiệu cfp_steps (plugin cần được bật cho event)
    mocker.patch(
        "pretalx.cfp.flow.flow.cfp_steps.send_robust", return_value=[(None, response)]
    )


def _plain(fields):
    # label/help_text được lưu dạng i18n {"en": ...}; quy về chuỗi để so với bảng
    return [{k: (v.get("en") if isinstance(v, dict) else v) for k, v in f.items()} for f in fields]


@pytest.mark.django_db
def test_U128_BB_01():
    event = EventFactory()
    event.cfp.settings["flow"] = None
    flow = CfPFlow(event)
    assert flow.config == {}
    steps = flow.steps
    assert [s.identifier for s in steps] == ["info", "questions", "user", "profile"]
    assert steps[0]._previous is None
    for i in range(len(steps) - 1):
        assert steps[i]._next is steps[i + 1]
        assert steps[i + 1]._previous is steps[i]


@pytest.mark.django_db
def test_U128_BB_02(mocker):
    event = EventFactory()
    event.cfp.settings["flow"] = {"steps": {"info": {"title": "X"}}}
    event.cfp.save()

    _plugin_response(mocker, [_CustomStep])
    flow = CfPFlow(event)

    assert str(flow.config["steps"]["info"]["title"]) == "X"
    ids = [s.identifier for s in flow.steps]
    assert ids == ["info", "questions", "mystep", "user", "profile"]
    idx = ids.index("mystep")
    assert flow.steps[idx]._previous is flow.steps[idx - 1]
    assert flow.steps[idx]._next is flow.steps[idx + 1]


@pytest.mark.django_db
def test_U128_BB_03():
    event = EventFactory()
    event.cfp.settings["flow"] = '{"steps": {"info": {"title": "X"}}}'
    event.cfp.save()
    flow = CfPFlow(event)
    assert str(flow.config["steps"]["info"]["title"]) == "X"


@pytest.mark.django_db
def test_U128_BB_04(mocker):
    event = EventFactory()
    warn = mocker.patch("pretalx.cfp.flow.flow.LOGGER.warning")

    _plugin_response(mocker, RuntimeError("boom"))
    flow = CfPFlow(event)

    warn.assert_called_once_with("boom")
    assert [s.identifier for s in flow.steps] == ["info", "questions", "user", "profile"]


@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: steps_dict ghi đè 'info' nhưng danh sách liên kết vẫn chứa cả 2 step",
    strict=True,
)
def test_U128_BB_05(mocker):
    event = EventFactory()

    _plugin_response(mocker, [_DupInfoStep])
    flow = CfPFlow(event)

    linked = []
    cur = flow.steps[0]
    while cur._previous:
        cur = cur._previous
    while cur:
        linked.append(cur.identifier)
        cur = getattr(cur, "_next", None)
    assert linked.count("info") == 1


@pytest.mark.django_db
def test_U129_BB_01():
    event = EventFactory()
    event.cfp.settings["flow"] = {"steps": {}}
    event.cfp.save()
    flow = CfPFlow(event)
    flow.update_field_config("info", "title", label="T", help_text="H")
    event.cfp.refresh_from_db()
    assert _plain(event.cfp.settings["flow"]["steps"]["info"]["fields"]) == [
        {"key": "title", "label": "T", "help_text": "H"}
    ]


@pytest.mark.django_db
def test_U129_BB_02():
    event = EventFactory()
    event.cfp.settings["flow"] = {
        "steps": {"info": {"fields": [{"key": "title", "label": "Old", "help_text": "OldH"}]}}
    }
    event.cfp.save()
    flow = CfPFlow(event)
    flow.update_field_config("info", "title", label="", help_text=None)
    event.cfp.refresh_from_db()
    assert _plain(event.cfp.settings["flow"]["steps"]["info"]["fields"]) == [
        {"key": "title", "label": "Old", "help_text": "OldH"}
    ]


@pytest.mark.django_db
@pytest.mark.xfail(
    reason="NGHI LỖI: config.copy() là shallow copy nên self.config không được cập nhật khi chưa có khóa 'steps'",
    strict=True,
)
def test_U129_BB_03():
    event = EventFactory()
    flow = CfPFlow(event)
    assert flow.config == {}
    flow.update_field_config("profile", "name", label="N")
    event.cfp.refresh_from_db()
    assert event.cfp.settings["flow"]["steps"]["profile"]["fields"] == [
        {"key": "name", "label": "N"}
    ]
    assert flow.config["steps"]["profile"]["fields"] == [{"key": "name", "label": "N"}]
