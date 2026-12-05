"""V2-344 (TeamView.perform_delete) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `warnings` (từ `check_access_permissions(self.request.organiser)`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-344 (TeamView.perform_delete) — Bộ test Phân hoạch (Equivalence Partitioning)
from contextlib import nullcontext
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import organiser as organiser_views
from pretalx.orga.views.organiser import TeamView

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
