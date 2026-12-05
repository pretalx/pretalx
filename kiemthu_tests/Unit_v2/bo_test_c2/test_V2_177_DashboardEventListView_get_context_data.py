from datetime import date, datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import dashboard
from pretalx.orga.views.dashboard import DashboardEventListView


def _setup(monkeypatch, events):
    fixed_now = datetime(2026, 6, 15, 0, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(dashboard, "now", lambda: fixed_now)
    spk = MagicMock(return_value=["s1"])
    monkeypatch.setattr(dashboard, "speaker_events_for_user", spk)
    view = DashboardEventListView()
    view.queryset = events
    view.__dict__["can_create_event"] = False
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))
    return view, spk


def test_V2_177_C2_01_empty_queryset_zero_loop(monkeypatch):
    """Phủ nhánh L82→L87 (thoát vòng lặp ngay, 0 lần lặp)."""
    view, spk = _setup(monkeypatch, [])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == []
    assert ctx["speaker_events"] == ["s1"]
    spk.assert_called_once_with(view.request.user)


def test_V2_177_C2_02_current_event_true_branch(monkeypatch):
    """Phủ nhánh L82→L83 (lặp 1 lần), L83→L84 (True), L82→L87 (thoát)."""
    e_cur = SimpleNamespace(date_to=date(2026, 6, 15))
    view, _ = _setup(monkeypatch, [e_cur])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == [e_cur]
    assert ctx["past_orga_events"] == []


def test_V2_177_C2_03_past_event_false_branch(monkeypatch):
    """Phủ nhánh L82→L83 (lặp 1 lần), L83→L86 (False), L82→L87 (thoát)."""
    e_past = SimpleNamespace(date_to=date(2026, 6, 14))
    view, _ = _setup(monkeypatch, [e_past])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == [e_past]


def test_V2_177_C2_04_two_events_both_branches(monkeypatch):
    """Phủ vòng lặp 2 lần với cả nhánh True và False trong cùng lượt gọi."""
    e_cur = SimpleNamespace(date_to=date(2026, 6, 20))
    e_past = SimpleNamespace(date_to=date(2026, 6, 1))
    view, _ = _setup(monkeypatch, [e_cur, e_past])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == [e_cur]
    assert ctx["past_orga_events"] == [e_past]
