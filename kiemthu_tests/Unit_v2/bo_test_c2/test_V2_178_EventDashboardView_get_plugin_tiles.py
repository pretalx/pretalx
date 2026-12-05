from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.views import dashboard
from pretalx.orga.views.dashboard import EventDashboardView


def _run(monkeypatch, responses):
    ev = SimpleNamespace(slug="conf")
    stub = MagicMock(return_value=responses)
    monkeypatch.setattr(dashboard.dashboard_tile, "send_robust", stub)
    view = SimpleNamespace(request=SimpleNamespace(event=ev))
    return EventDashboardView.get_plugin_tiles(view), stub, ev


def test_V2_178_C2_01_zero_responses_exit_loop_immediately(monkeypatch):
    """Phủ nhánh L301→L306 (thoát vòng lặp ngay, 0 lần lặp)."""
    result, stub, ev = _run(monkeypatch, [])
    assert result == []
    stub.assert_called_once_with(sender=ev)


def test_V2_178_C2_02_list_response_true_branch(monkeypatch):
    """Phủ nhánh L301→L302 (lặp), L302→L303 (True), L301→L306 (thoát)."""
    result, _, _ = _run(monkeypatch, [("r1", ["tile1", "tile2"])])
    assert result == ["tile1", "tile2"]


def test_V2_178_C2_03_non_list_response_false_branch(monkeypatch):
    """Phủ nhánh L301→L302 (lặp), L302→L305 (False), L301→L306 (thoát)."""
    result, _, _ = _run(monkeypatch, [("r1", "tile1")])
    assert result == ["tile1"]


def test_V2_178_C2_04_two_responses_both_branches(monkeypatch):
    """Phủ vòng lặp 2 lần đi qua cả hai nhánh True và False."""
    result, _, _ = _run(monkeypatch, [("r1", ["t1"]), ("r2", "t2")])
    assert result == ["t1", "t2"]
