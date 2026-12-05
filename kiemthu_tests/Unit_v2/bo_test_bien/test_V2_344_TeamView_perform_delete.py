"""V2-344 (TeamView.perform_delete) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `warnings` (từ `check_access_permissions(self.request.organiser)`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-344 (TeamView.perform_delete) — Bộ test Giá trị biên & Cận biên (BVA)
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import TeamView

pytestmark = pytest.mark.unit


def _run_with_warnings(monkeypatch, warnings_list):
    success_mock = MagicMock()
    warning_mock = MagicMock()
    monkeypatch.setattr(organiser_views.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(
        organiser_views, "check_access_permissions", lambda org: warnings_list
    )
    monkeypatch.setattr(organiser_views.messages, "success", success_mock)
    monkeypatch.setattr(organiser_views.messages, "warning", warning_mock)

    view = TeamView()
    view.object = SimpleNamespace(
        log_action=MagicMock(),
        invites=SimpleNamespace(all=lambda: SimpleNamespace(delete=MagicMock())),
        delete=MagicMock(),
    )
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1), organiser=SimpleNamespace())
    result = view.perform_delete()
    return result, view.request, success_mock, warning_mock


def test_V2_344_BB_03_boundary_zero_warnings(monkeypatch):
    result, req, success_mock, warning_mock = _run_with_warnings(monkeypatch, [])

    assert result is True
    success_mock.assert_called_once()
    warning_mock.assert_not_called()


def test_V2_344_BB_04_adjacent_boundary_one_warning(monkeypatch):
    result, req, success_mock, warning_mock = _run_with_warnings(
        monkeypatch, [("k1", "Only warning")]
    )

    assert result is True
    warning_mock.assert_called_once_with(req, "Only warning")


def test_V2_344_BB_05_adjacent_boundary_two_warnings(monkeypatch):
    result, req, success_mock, warning_mock = _run_with_warnings(
        monkeypatch, [("k1", "W1"), ("k2", "W2")]
    )

    assert result is True
    assert [c.args for c in warning_mock.call_args_list] == [
        (req, "W1"),
        (req, "W2"),
    ]
