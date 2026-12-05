# V2-356 (SubmissionSignup.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock
import pytest
from pretalx.common.text.phrases import phrases
from pretalx.orga.views import submission as submission_views
from pretalx.orga.views.submission import SubmissionSignup


pytestmark = pytest.mark.unit


def test_V2_356_c2_form_valid(monkeypatch):
    """Phủ nhánh L971->L972 (Đúng): form.is_valid() == True."""
    msg_mock = MagicMock()
    redirect_mock = MagicMock(return_value="redirected")
    monkeypatch.setattr(submission_views.messages, "success", msg_mock)
    monkeypatch.setattr(submission_views, "redirect", redirect_mock)

    form = MagicMock()
    form.is_valid.return_value = True
    req = SimpleNamespace()
    view = SimpleNamespace(
        capacity_form=form,
        request=req,
        submission=SimpleNamespace(orga_urls=SimpleNamespace(signup="/signup/")),
        get=MagicMock(),
    )

    result = SubmissionSignup.post(view, req)

    assert result == "redirected"
    form.save.assert_called_once_with()
    msg_mock.assert_called_once_with(req, phrases.base.saved)
    redirect_mock.assert_called_once_with("/signup/")
    view.get.assert_not_called()


def test_V2_356_c2_form_invalid(monkeypatch):
    """Phủ nhánh L971->L975 (Sai): form.is_valid() == False."""
    msg_mock = MagicMock()
    monkeypatch.setattr(submission_views.messages, "success", msg_mock)

    form = MagicMock()
    form.is_valid.return_value = False
    req = SimpleNamespace()
    view = SimpleNamespace(
        capacity_form=form,
        request=req,
        submission=SimpleNamespace(orga_urls=SimpleNamespace(signup="/signup/")),
        get=MagicMock(return_value="get_response"),
    )

    result = SubmissionSignup.post(view, req, 1, x=2)

    assert result == "get_response"
    form.save.assert_not_called()
    msg_mock.assert_not_called()
    view.get.assert_called_once_with(req, 1, x=2)
