from types import SimpleNamespace

import pytest
from django.test import RequestFactory
from django.urls import reverse
from django.views.generic import FormView

from pretalx.orga.views import auth as auth_views
from pretalx.orga.views.auth import RecoverView, VerifyView

pytestmark = pytest.mark.unit


def test_verify_view_get_success_url_pops_session_next_for_same_user():
    user = SimpleNamespace(pk=1)
    view = VerifyView()
    view.request = SimpleNamespace(
        user=user,
        session={"verification_next": "/orga/custom-next/"},
    )

    result = view.get_success_url(user)

    assert result == "/orga/custom-next/"
    assert "verification_next" not in view.request.session


def test_verify_view_get_success_url_falls_back_to_event_list_for_same_user():
    user = SimpleNamespace(pk=1)
    view = VerifyView()
    view.request = SimpleNamespace(user=user, session={})

    result = view.get_success_url(user)

    assert result == reverse("orga:event.list")


def test_verify_view_get_success_url_builds_login_redirect_for_other_user(monkeypatch):
    captured = {}

    def fake_build_login_redirect_url(request, target):
        captured["args"] = (request, target)
        return "/login/?next=" + target

    monkeypatch.setattr(
        auth_views, "build_login_redirect_url", fake_build_login_redirect_url
    )

    view = VerifyView()
    view.request = SimpleNamespace(user=SimpleNamespace(pk=1), session={})

    result = view.get_success_url(SimpleNamespace(pk=2))

    assert result == f"/login/?next={reverse('orga:event.list')}"
    assert captured["args"] == (None, reverse("orga:event.list"))


def test_recover_view_dispatch_sets_user_and_delegates_to_super(monkeypatch):
    user = SimpleNamespace(pk=5)
    view = RecoverView()
    monkeypatch.setattr(view, "get_user", lambda: user)
    called = {}

    def fake_dispatch(self, request, *args, **kwargs):
        called["request"] = request
        called["args"] = args
        called["kwargs"] = kwargs
        return "dispatched"

    monkeypatch.setattr(FormView, "dispatch", fake_dispatch)
    request = RequestFactory().get("/orga/recover/abc/")

    result = view.dispatch(request, "pos", token="abc")

    assert result == "dispatched"
    assert view.user is user
    assert called == {"request": request, "args": ("pos",), "kwargs": {"token": "abc"}}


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
