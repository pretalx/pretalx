"""V2-344 (TeamView.perform_delete) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): check_access_permissions(self.request.organiser)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.object, self.request.user, self.request.organiser
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import TeamView

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

pytestmark = pytest.mark.unit

def _setup_view(monkeypatch, warnings_list):
    success_mock = MagicMock()
    warning_mock = MagicMock()
    check_mock = MagicMock(return_value=warnings_list)

    monkeypatch.setattr(organiser_views.transaction, "atomic", lambda: nullcontext())
    monkeypatch.setattr(organiser_views, "check_access_permissions", check_mock)
    monkeypatch.setattr(organiser_views.messages, "success", success_mock)
    monkeypatch.setattr(organiser_views.messages, "warning", warning_mock)

    invites_qs = SimpleNamespace(delete=MagicMock())
    team_obj = SimpleNamespace(
        log_action=MagicMock(),
        invites=SimpleNamespace(all=MagicMock(return_value=invites_qs)),
        delete=MagicMock(),
    )
    user = SimpleNamespace(pk=7)
    organiser = SimpleNamespace(slug="org")
    view = TeamView()
    view.object = team_obj
    view.request = SimpleNamespace(user=user, organiser=organiser)
    return view, team_obj, invites_qs, check_mock, success_mock, warning_mock

def test_V2_344_BB_01_delete_without_warnings(monkeypatch):
    view, team_obj, invites_qs, check_mock, success_mock, warning_mock = _setup_view(
        monkeypatch, []
    )

    result = view.perform_delete()

    assert result is True
    team_obj.log_action.assert_called_once_with(
        "pretalx.team.delete", person=view.request.user, orga=True
    )
    invites_qs.delete.assert_called_once_with()
    team_obj.delete.assert_called_once_with()
    check_mock.assert_called_once_with(view.request.organiser)
    success_mock.assert_called_once_with(view.request, "The team was removed.")
    warning_mock.assert_not_called()

def test_V2_344_BB_02_delete_with_multiple_warnings(monkeypatch):
    warnings = [("c1", "Warn 1"), ("c2", "Warn 2")]
    view, team_obj, invites_qs, check_mock, success_mock, warning_mock = _setup_view(
        monkeypatch, warnings
    )

    result = view.perform_delete()

    assert result is True
    team_obj.delete.assert_called_once_with()
    invites_qs.delete.assert_called_once_with()
    success_mock.assert_called_once_with(view.request, "The team was removed.")
    assert [c.args for c in warning_mock.call_args_list] == [
        (view.request, "Warn 1"),
        (view.request, "Warn 2"),
    ]

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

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
