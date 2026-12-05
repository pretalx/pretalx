# U288 (VerifyView.get_success_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from django.urls import reverse
from django.views.generic import FormView
from pretalx.orga.views import auth as auth_views
from pretalx.orga.views.auth import RecoverView, VerifyView


pytestmark = pytest.mark.unit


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
