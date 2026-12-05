# U117 (EventMiddleware._select_locale) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django.core.exceptions import DisallowedHost
from django.http import Http404, HttpResponse
from django.test import RequestFactory
from django.urls import Resolver404
from pretalx.common.middleware import event as event_mod


pytestmark = pytest.mark.unit

def _make_request(path="/", host="pretalx.example.com", scheme="https"):
    request = RequestFactory().get(path, HTTP_HOST=host, secure=(scheme == "https"))
    request.user = SimpleNamespace(is_authenticated=False, timezone="UTC")
    return request


def test_select_locale_event_user_default_and_invalid_timezone(monkeypatch, settings):
    mw = event_mod.EventMiddleware(lambda req: HttpResponse("ok"))
    monkeypatch.setattr(event_mod, "get_language_from_query", lambda r, s: None)
    monkeypatch.setattr(event_mod, "get_language_from_user", lambda r, s: None)
    monkeypatch.setattr(event_mod, "get_language_from_cookie", lambda r, s: None)
    monkeypatch.setattr(event_mod, "get_language_from_browser", lambda r, s: None)
    monkeypatch.setattr(event_mod, "get_language_from_event", lambda r, s: None)

    # 1. Event timezone
    req = _make_request("/")
    req.event = SimpleNamespace(locales=["de"], timezone="Europe/Berlin")
    mw._select_locale(req)
    assert req.LANGUAGE_CODE == settings.LANGUAGE_CODE
    assert req.timezone == "Europe/Berlin"

    # 2. Authenticated user timezone
    req = _make_request("/")
    req.event = None
    req.user = SimpleNamespace(is_authenticated=True, timezone="America/New_York")
    mw._select_locale(req)
    assert req.timezone == "America/New_York"

    # 3. Default settings.TIME_ZONE
    req = _make_request("/")
    req.event = None
    req.user = SimpleNamespace(is_authenticated=False)
    mw._select_locale(req)
    assert req.timezone == settings.TIME_ZONE

    # 4. Invalid timezone is suppressed
    req = _make_request("/")
    req.event = SimpleNamespace(locales=["en"], timezone="Invalid/Zone")
    mw._select_locale(req)
    assert not hasattr(req, "timezone")
