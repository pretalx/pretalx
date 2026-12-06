"""V2-177 (DashboardEventListView.get_context_data) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): `self.queryset` (phân loại theo `event.date_to` so với `now().date()`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.user
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from datetime import date, datetime, timezone
from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.views import dashboard
from pretalx.orga.views.dashboard import DashboardEventListView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _setup(monkeypatch, events, speaker_events=None):
    fixed_now = datetime(2026, 6, 15, 12, 0, 0, tzinfo=timezone.utc)
    monkeypatch.setattr(dashboard, "now", lambda: fixed_now)
    spk_stub = MagicMock(return_value=speaker_events if speaker_events is not None else [])
    monkeypatch.setattr(dashboard, "speaker_events_for_user", spk_stub)

    view = DashboardEventListView()
    view.queryset = events
    view.__dict__["can_create_event"] = False
    user = SimpleNamespace(pk=1)
    view.request = SimpleNamespace(user=user)
    return view, user, spk_stub

def test_V2_177_BB_01_empty_queryset(monkeypatch):
    view, user, spk_stub = _setup(monkeypatch, [], speaker_events=["spk1"])

    ctx = view.get_context_data(extra="x")

    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == []
    assert ctx["speaker_events"] == ["spk1"]
    assert ctx["extra"] == "x"
    spk_stub.assert_called_once_with(user)

def test_V2_177_BB_02_only_current_events_reversed_order(monkeypatch):
    e1 = SimpleNamespace(slug="e1", date_to=date(2026, 6, 20))
    e2 = SimpleNamespace(slug="e2", date_to=date(2026, 7, 1))
    view, _, _ = _setup(monkeypatch, [e1, e2])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == [e2, e1]
    assert ctx["past_orga_events"] == []

def test_V2_177_BB_03_only_past_events_preserved_order(monkeypatch):
    p1 = SimpleNamespace(slug="p1", date_to=date(2026, 5, 1))
    p2 = SimpleNamespace(slug="p2", date_to=date(2026, 6, 1))
    view, _, _ = _setup(monkeypatch, [p1, p2])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == []
    assert ctx["past_orga_events"] == [p1, p2]

def test_V2_177_BB_04_mixed_current_and_past_events(monkeypatch):
    c1 = SimpleNamespace(slug="c1", date_to=date(2026, 6, 15))
    p1 = SimpleNamespace(slug="p1", date_to=date(2026, 6, 10))
    c2 = SimpleNamespace(slug="c2", date_to=date(2026, 6, 20))
    view, _, _ = _setup(monkeypatch, [c1, p1, c2])

    ctx = view.get_context_data()

    assert ctx["current_orga_events"] == [c2, c1]
    assert ctx["past_orga_events"] == [p1]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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

def test_V2_177_BB_10_near_boundary_one_current_event(monkeypatch):
    e1 = SimpleNamespace(date_to=date(2026, 6, 20))
    ctx = _run(monkeypatch, [e1])
    assert ctx["current_orga_events"] == [e1]
    assert ctx["past_orga_events"] == []
