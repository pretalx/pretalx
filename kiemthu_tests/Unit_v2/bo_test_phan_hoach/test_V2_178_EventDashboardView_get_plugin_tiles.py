"""V2-178 (EventDashboardView.get_plugin_tiles) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `dashboard_tile.send_robust` responses (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import dashboard
from pretalx.orga.views.dashboard import EventDashboardView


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
