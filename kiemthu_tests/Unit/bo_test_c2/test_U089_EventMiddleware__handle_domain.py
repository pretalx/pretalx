# U089 (EventMiddleware._handle_domain) — Bộ test Hộp trắng (C2)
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


def test_handle_domain_branches(monkeypatch, settings):
    settings.DEBUG = False
    settings.SITE_NETLOC = "main.example.com"
    settings.SITE_URL = "https://main.example.com"
    mw = event_mod.EventMiddleware(lambda req: HttpResponse("ok"))

    # 1. ANY_DOMAIN_ALLOWED or /api/
    req = _make_request("/api/events/")
    req.host, req.port = "custom.example.com", ""
    req.event = None
    assert (
        mw._handle_domain(req, SimpleNamespace(url_name="other"), "custom.example.com")
        is None
    )

    # 2. request.event is set -> delegates to _handle_event_domain
    req = _make_request("/e/")
    req.host, req.port = "main.example.com", ""
    req.event = SimpleNamespace()
    monkeypatch.setattr(mw, "_handle_event_domain", lambda r: "event-domain-result")
    assert (
        mw._handle_domain(req, SimpleNamespace(url_name="other"), "main.example.com")
        == "event-domain-result"
    )

    # 3. Not custom domain (default domain)
    req = _make_request("/")
    req.host, req.port = "main.example.com", ""
    req.event = None
    assert (
        mw._handle_domain(req, SimpleNamespace(url_name="other"), "main.example.com")
        is None
    )

    # 4. Custom domain + /orga path -> redirect to SITE_URL
    req = _make_request("/orga/login/")
    req.host, req.port = "custom.example.com", ""
    req.event = None
    res = mw._handle_domain(
        req, SimpleNamespace(url_name="other"), "custom.example.com"
    )
    assert res.status_code == 302
    assert res["Location"] == "https://main.example.com/orga/login/"

    # 5. Custom domain with public event -> redirect to public event
    req = _make_request("/")
    req.host, req.port = "custom.example.com", ""
    req.event = None
    public_event = SimpleNamespace(
        urls=SimpleNamespace(
            base=SimpleNamespace(full=lambda: "https://custom.example.com/ev/")
        )
    )
    monkeypatch.setattr(
        event_mod,
        "events_for_custom_domain",
        lambda scheme, host, domain: SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(first=lambda: public_event)
        ),
    )
    res = mw._handle_domain(
        req, SimpleNamespace(url_name="other"), "custom.example.com"
    )
    assert res.status_code == 302
    assert res["Location"] == "https://custom.example.com/ev/"

    # 6. Custom domain with events, none public -> returns None
    monkeypatch.setattr(
        event_mod,
        "events_for_custom_domain",
        lambda scheme, host, domain: SimpleNamespace(
            filter=lambda **kw: SimpleNamespace(first=lambda: None)
        ),
    )
    assert (
        mw._handle_domain(req, SimpleNamespace(url_name="other"), "custom.example.com")
        is None
    )

    # 7. Custom domain with no events -> raises DisallowedHost
    monkeypatch.setattr(
        event_mod, "events_for_custom_domain", lambda scheme, host, domain: []
    )
    with pytest.raises(DisallowedHost):
        mw._handle_domain(
            req, SimpleNamespace(url_name="other"), "custom.example.com"
        )
