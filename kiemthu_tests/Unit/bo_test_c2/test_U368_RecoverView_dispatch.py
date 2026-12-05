# U368 (RecoverView.dispatch) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from django.urls import reverse
from django.views.generic import FormView
from pretalx.orga.views import auth as auth_views
from pretalx.orga.views.auth import RecoverView, VerifyView


pytestmark = pytest.mark.unit


def test_recover_view_dispatch_handles_missing_user(monkeypatch):
    view = RecoverView()

    def raise_missing():
        raise auth_views.User.DoesNotExist()

    monkeypatch.setattr(view, "get_user", raise_missing)
    monkeypatch.setattr(view, "token_invalid", lambda: "invalid-token-response")
    request = RequestFactory().get("/orga/recover/abc/")

    result = view.dispatch(request, token="abc")

    assert result == "invalid-token-response"
    assert view.user is None
