# V2-341 (ComposeTeamsMail.form_valid) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest
from django.http import HttpResponse

from pretalx.orga.views import mails as mails_views
from pretalx.orga.views.mails import ComposeMailBaseView, ComposeTeamsMail

pytestmark = pytest.mark.unit


def test_c2_branch_L601_to_L602_preview_true(monkeypatch):
    """Phủ nhánh L601->L602 (Đúng): action == 'preview' -> super().form_valid(form)."""
    expected = HttpResponse("preview-ok")
    super_mock = MagicMock(return_value=expected)
    monkeypatch.setattr(ComposeMailBaseView, "form_valid", super_mock)

    view = ComposeTeamsMail()
    view.request = SimpleNamespace(POST={"action": "preview"})
    form = MagicMock()

    result = view.form_valid(form)

    assert result is expected
    super_mock.assert_called_once_with(form)
    form.save.assert_not_called()


def test_c2_branch_L601_to_L603_preview_false(monkeypatch):
    """Phủ nhánh L601->L603 (Sai): action != 'preview' -> save, message, redirect."""
    msg_calls = []
    monkeypatch.setattr(
        mails_views.messages, "success", lambda req, text: msg_calls.append((req, str(text)))
    )
    redirect_calls = []
    sentinel = object()
    monkeypatch.setattr(
        mails_views, "redirect", lambda url: (redirect_calls.append(url), sentinel)[1]
    )

    view = ComposeTeamsMail()
    view.request = SimpleNamespace(POST={"action": "send"})
    view.get_success_url = lambda: "/orga/mails/outbox/"
    form = SimpleNamespace(save=MagicMock(return_value=[object(), object(), object()]))

    result = view.form_valid(form)

    assert result is sentinel
    form.save.assert_called_once_with()
    assert msg_calls == [(view.request, "3 emails have been sent.")]
    assert redirect_calls == ["/orga/mails/outbox/"]
