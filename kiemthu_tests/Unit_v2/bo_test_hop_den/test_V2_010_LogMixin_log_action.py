"""V2-010 (LogMixin.log_action) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): old_data/new_data
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self._state.adding / self.pk, action, data, person/orga/content_object
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.db import models

from pretalx.common.models.mixins import LogMixin


class _DummySubmission(LogMixin):
    log_prefix = "pretalx.submission"
    _meta = SimpleNamespace(
        get_field=lambda name: models.ForeignKey("event.Event", on_delete=models.CASCADE)
        if name == "event"
        else None
    )

    def __init__(self, *, pk=1, adding=False, event_id=7):
        self.pk = pk
        self._state = SimpleNamespace(adding=adding)
        self.event_id = event_id


def _stub_activity_log_create(monkeypatch):
    created = []

    def _create(**kwargs):
        entry = SimpleNamespace(**kwargs)
        created.append(entry)
        return entry

    monkeypatch.setattr(
        "pretalx.common.models.mixins.ActivityLog.objects",
        SimpleNamespace(create=_create),
    )
    return created


# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===


def test_V2_010_BB_01(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    log = sub.log_action(".update")
    assert log.action_type == "pretalx.submission.update"
    assert log.content_object == sub
    assert log.person is None
    assert log.data is None
    assert log.is_orga_action is False


def test_V2_010_BB_02(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission(pk=1, event_id=42)
    user = SimpleNamespace(pk=10, email="user@example.com")
    log = sub.log_action(
        "pretalx.submission.update",
        data={"note": "x"},
        old_data={"title": "A"},
        new_data={"title": "B"},
        person=user,
        orga=True,
    )
    assert log.action_type == "pretalx.submission.update"
    assert log.person == user
    assert log.is_orga_action is True
    assert log.event_id == sub.event_id
    assert log.data == {"note": "x", "changes": {"title": {"old": "A", "new": "B"}}}


# NGHI LỖI: thay đổi đối số đầu vào của caller
def test_V2_010_BB_03(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    review = SimpleNamespace(pk=99)
    d = {"api_key": "abc", "password": ""}
    log = sub.log_action("pretalx.review.create", data=d, content_object=review)
    assert log.content_object == review
    assert log.data == {"api_key": "********", "password": ""}
    assert d == {"api_key": "abc", "password": ""}


def test_V2_010_BB_04(monkeypatch):
    created = _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission(pk=None, adding=True)
    assert sub.log_action("pretalx.submission.create") is None
    assert len(created) == 0


def test_V2_010_BB_05():
    class Dummy(LogMixin):
        _state = SimpleNamespace(adding=False)
        pk = "abc"

    assert Dummy().log_action("x.y") is None


def test_V2_010_BB_06():
    class Dummy(LogMixin):
        _state = SimpleNamespace(adding=False)
        pk = 1
        log_prefix = None

    assert Dummy().log_action(".update") is None


def test_V2_010_BB_07():
    sub = _DummySubmission()
    with pytest.raises(
        TypeError, match="Logged data should always be a dictionary, not <class 'list'>."
    ):
        sub.log_action(".update", data=["x"])


# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===


def test_V2_010_BB_08(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    assert sub.log_action(".update", old_data={"title": "A"}, new_data={"title": "A"}) is None


def test_V2_010_BB_09(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    log = sub.log_action(".update", data={"note": "x"}, old_data={"t": "A"}, new_data={"t": "A"})
    assert log.data == {"note": "x"}


def test_V2_010_BB_10(monkeypatch):
    _stub_activity_log_create(monkeypatch)
    sub = _DummySubmission()
    log = sub.log_action(".update", old_data={"title": "A"}, new_data={"title": "B"})
    assert log.data == {"changes": {"title": {"old": "A", "new": "B"}}}
