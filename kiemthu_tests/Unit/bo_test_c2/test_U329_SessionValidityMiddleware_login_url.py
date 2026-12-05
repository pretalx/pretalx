# U329 (SessionValidityMiddleware.login_url) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import BadRequest
from django.http import HttpResponse
from django.test import RequestFactory
from pretalx.common.middleware import security as security_mod


pytestmark = pytest.mark.unit


def test_session_validity_middleware_login_url(monkeypatch):
    monkeypatch.setattr(security_mod, "reverse", lambda name: "/orga/login/")
    req_without_event = SimpleNamespace()
    assert (
        security_mod.SessionValidityMiddleware.login_url(req_without_event)
        == "/orga/login/"
    )

    req_with_event = SimpleNamespace(
        event=SimpleNamespace(orga_urls=SimpleNamespace(login="/orga/event/e1/login/"))
    )
    assert (
        security_mod.SessionValidityMiddleware.login_url(req_with_event)
        == "/orga/event/e1/login/"
    )
