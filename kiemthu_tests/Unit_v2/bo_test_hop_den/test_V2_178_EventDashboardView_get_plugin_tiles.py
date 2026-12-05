"""V2-178 (EventDashboardView.get_plugin_tiles) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): `dashboard_tile.send_robust` responses
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock
from pretalx.orga.views import dashboard
from pretalx.orga.views.dashboard import EventDashboardView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

def _run(monkeypatch, responses):
    ev = SimpleNamespace(slug="conf")
    stub = MagicMock(return_value=responses)
    monkeypatch.setattr(dashboard.dashboard_tile, "send_robust", stub)
    view = SimpleNamespace(request=SimpleNamespace(event=ev))
    result = EventDashboardView.get_plugin_tiles(view)
    return result, stub, ev

def test_V2_178_BB_01_empty_responses(monkeypatch):
    result, stub, ev = _run(monkeypatch, [])
    assert result == []
    stub.assert_called_once_with(sender=ev)

def test_V2_178_BB_02_list_response_extends_tiles(monkeypatch):
    result, _, _ = _run(monkeypatch, [("r1", [{"a": 1}, {"b": 2}])])
    assert result == [{"a": 1}, {"b": 2}]

def test_V2_178_BB_03_single_object_response_appends_tile(monkeypatch):
    result, _, _ = _run(monkeypatch, [("r1", {"a": 1})])
    assert result == [{"a": 1}]

def test_V2_178_BB_04_mixed_list_and_single_responses(monkeypatch):
    result, _, _ = _run(monkeypatch, [("r1", [{"a": 1}, {"b": 2}]), ("r2", {"c": 3})])
    assert result == [{"a": 1}, {"b": 2}, {"c": 3}]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _run_bva(monkeypatch, responses):
    ev = SimpleNamespace(slug="conf")
    monkeypatch.setattr(dashboard.dashboard_tile, "send_robust", MagicMock(return_value=responses))
    view = SimpleNamespace(request=SimpleNamespace(event=ev))
    return EventDashboardView.get_plugin_tiles(view)

def test_V2_178_BB_05_boundary_zero_receivers(monkeypatch):
    assert _run_bva(monkeypatch, []) == []

def test_V2_178_BB_06_near_boundary_one_receiver_empty_list(monkeypatch):
    assert _run_bva(monkeypatch, [("r1", [])]) == []

def test_V2_178_BB_07_near_boundary_one_receiver_single_item_list(monkeypatch):
    assert _run_bva(monkeypatch, [("r1", [{"t": 1}])]) == [{"t": 1}]

def test_V2_178_BB_08_near_boundary_two_receivers(monkeypatch):
    assert _run_bva(monkeypatch, [("r1", {"t": 1}), ("r2", [{"t": 2}])]) == [{"t": 1}, {"t": 2}]
