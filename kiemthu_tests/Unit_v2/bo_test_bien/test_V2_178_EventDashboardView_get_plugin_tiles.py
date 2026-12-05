"""V2-178 (EventDashboardView.get_plugin_tiles) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `dashboard_tile.send_robust` responses (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import dashboard
from pretalx.orga.views.dashboard import EventDashboardView


def _run(monkeypatch, responses):
    ev = SimpleNamespace(slug="conf")
    monkeypatch.setattr(dashboard.dashboard_tile, "send_robust", MagicMock(return_value=responses))
    view = SimpleNamespace(request=SimpleNamespace(event=ev))
    return EventDashboardView.get_plugin_tiles(view)


def test_V2_178_BB_05_boundary_zero_receivers(monkeypatch):
    assert _run(monkeypatch, []) == []


def test_V2_178_BB_06_near_boundary_one_receiver_empty_list(monkeypatch):
    assert _run(monkeypatch, [("r1", [])]) == []


def test_V2_178_BB_07_near_boundary_one_receiver_single_item_list(monkeypatch):
    assert _run(monkeypatch, [("r1", [{"t": 1}])]) == [{"t": 1}]


def test_V2_178_BB_08_near_boundary_two_receivers(monkeypatch):
    assert _run(monkeypatch, [("r1", {"t": 1}), ("r2", [{"t": 2}])]) == [{"t": 1}, {"t": 2}]
