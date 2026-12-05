# V2-343 (TeamView.form_handler) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.common.views.generic import OrgaCRUDView
from pretalx.orga.views.organiser import TeamView

pytestmark = pytest.mark.unit


def test_c2_branch_L151_to_L152_true(monkeypatch):
    """Phủ nhánh L151->L152 (Đúng): action == 'update' và POST['form'] == 'invite'."""
    sentinel = object()
    super_mock = MagicMock()
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "update"
    view.invite_form_handler = MagicMock(return_value=sentinel)
    req = SimpleNamespace(POST={"form": "invite"})

    result = view.form_handler(req)

    assert result is sentinel
    view.invite_form_handler.assert_called_once_with(req)
    super_mock.assert_not_called()


def test_c2_branch_L151_to_L153_false(monkeypatch):
    """Phủ nhánh L151->L153 (Sai): không thỏa điều kiện -> gọi super().form_handler."""
    sentinel = object()
    super_mock = MagicMock(return_value=sentinel)
    monkeypatch.setattr(OrgaCRUDView, "form_handler", super_mock)

    view = TeamView()
    view.action = "update"
    view.invite_form_handler = MagicMock()
    req = SimpleNamespace(POST={})

    result = view.form_handler(req, 10, extra=True)

    assert result is sentinel
    super_mock.assert_called_once_with(req, 10, extra=True)
    view.invite_form_handler.assert_not_called()
