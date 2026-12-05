"""V2-177 (DashboardEventListView.get_context_data) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.queryset` (phân loại theo `event.date_to` so với `now().date()`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from datetime import date, datetime, timezone
from types import SimpleNamespace

from pretalx.orga.views import dashboard
from pretalx.orga.views.dashboard import DashboardEventListView


def _run(monkeypatch, events):
    fixed_now = datetime(2026, 6, 15, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(dashboard, "now", lambda: fixed_now)
    monkeypatch.setattr(dashboard, "speaker_events_for_user", lambda user: [])

    view = DashboardEventListView()
    view.queryset = events
    view.__dict__["can_create_event"] = False
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1))
    return view.get_context_data()


def test_V2_177_BB_05_boundary_date_to_equals_today(monkeypatch):
    e = SimpleNamespace(date_to=date(2026, 6, 15))
    ctx = _run(monkeypatch, [e])
    assert ctx["current_orga_events"] == [e]
    assert ctx["past_orga_events"] == []


def test_V2_177_BB_06_near_boundary_date_to_yesterday(monkeypatch):
    e = SimpleNamespace(date_to=date(2026, 6, 14))
    ctx = _run(monkeypatch, [e])
    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == [e]


def test_V2_177_BB_07_near_boundary_date_to_tomorrow(monkeypatch):
    e = SimpleNamespace(date_to=date(2026, 6, 16))
    ctx = _run(monkeypatch, [e])
    assert ctx["current_orga_events"] == [e]
    assert ctx["past_orga_events"] == []


def test_V2_177_BB_08_boundary_zero_events(monkeypatch):
    ctx = _run(monkeypatch, [])
    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == []


def test_V2_177_BB_09_near_boundary_two_current_events(monkeypatch):
    e1 = SimpleNamespace(date_to=date(2026, 6, 15))
    e2 = SimpleNamespace(date_to=date(2026, 6, 16))
    ctx = _run(monkeypatch, [e1, e2])
    assert ctx["current_orga_events"] == [e2, e1]
    assert ctx["past_orga_events"] == []
