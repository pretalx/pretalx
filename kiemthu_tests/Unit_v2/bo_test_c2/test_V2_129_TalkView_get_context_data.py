from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.agenda.views.talk import TalkMixin, TalkView


def _make_schedule(slots):
    qs = MagicMock()
    qs.select_related.return_value = qs
    qs.order_by.return_value = slots
    talks = MagicMock()
    talks.filter.return_value = qs
    return SimpleNamespace(talks=talks)


def test_V2_129_C2_branch_L116_true_no_perm(monkeypatch):
    """Phủ nhánh L116->L117 (if not has_perm: Đúng)."""
    monkeypatch.setattr(TalkMixin, "get_context_data", lambda self, **kw: {})
    view = TalkView()
    view.submission = SimpleNamespace(sorted_speakers=["S1"])
    view.scheduling_information_visible = True
    schedule = _make_schedule(["slot1"])
    view.request = SimpleNamespace(
        event=SimpleNamespace(current_schedule=schedule, wip_schedule=None),
        user=SimpleNamespace(has_perm=MagicMock(return_value=False)),
    )
    view.get_slot_context = MagicMock(return_value={"k": "v"})

    ctx = view.get_context_data()
    assert ctx == {"speakers": ["S1"]}
    view.get_slot_context.assert_not_called()


def test_V2_129_C2_branch_L116_false_L123_true(monkeypatch):
    """Phủ nhánh L116->L118 (Sai) và L123->L124 (Đúng)."""
    monkeypatch.setattr(TalkMixin, "get_context_data", lambda self, **kw: {})
    view = TalkView()
    view.submission = SimpleNamespace(sorted_speakers=["S1"])
    view.scheduling_information_visible = True
    schedule = _make_schedule(["slot1"])
    view.request = SimpleNamespace(
        event=SimpleNamespace(current_schedule=schedule, wip_schedule=None),
        user=SimpleNamespace(has_perm=MagicMock(return_value=True)),
    )
    view.get_slot_context = MagicMock(return_value={"slot_ctx": 123})

    ctx = view.get_context_data()
    assert ctx["talk_slots"] == ["slot1"]
    assert ctx["slot_ctx"] == 123
    view.get_slot_context.assert_called_once_with(["slot1"])


def test_V2_129_C2_branch_L116_false_L123_false(monkeypatch):
    """Phủ nhánh L116->L118 (Sai) và L123->L125 (Sai)."""
    monkeypatch.setattr(TalkMixin, "get_context_data", lambda self, **kw: {})
    view = TalkView()
    view.submission = SimpleNamespace(sorted_speakers=["S1"])
    view.scheduling_information_visible = False
    wip = _make_schedule(["slot2"])
    view.request = SimpleNamespace(
        event=SimpleNamespace(current_schedule=None, wip_schedule=wip),
        user=SimpleNamespace(has_perm=MagicMock(return_value=True)),
    )
    view.get_slot_context = MagicMock(return_value={"slot_ctx": 123})

    ctx = view.get_context_data()
    assert ctx["talk_slots"] == ["slot2"]
    assert "slot_ctx" not in ctx
    view.get_slot_context.assert_not_called()
