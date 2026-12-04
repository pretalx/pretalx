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


def test_call_resolver404_attaches_event_from_path_and_reraises(monkeypatch):
    mw = event_mod.EventMiddleware(lambda req: HttpResponse("ok"))
    request = _make_request("/missing/")
    attached = []
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: (_ for _ in ()).throw(Resolver404({"path": path})),
    )
    monkeypatch.setattr(
        mw, "_attach_event_from_path", lambda req: attached.append(req)
    )

    with pytest.raises(Resolver404):
        mw(request)

    assert attached == [request]


def test_call_returns_early_on_domain_redirect(monkeypatch):
    mw = event_mod.EventMiddleware(lambda req: HttpResponse("ok"))
    request = _make_request("/event/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(namespaces=[], url_name="event.index"),
    )
    monkeypatch.setattr(mw, "_attach_event", lambda req, url: None)
    early_resp = HttpResponse("redirect", status=302)
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: early_resp)

    assert mw(request) is early_resp


def test_call_plugin_visibility_check_raises_404_when_not_in_event_plugins(
    monkeypatch,
):
    mw = event_mod.EventMiddleware(lambda req: HttpResponse("ok"))
    request = _make_request("/e/p/myplugin/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(
            namespaces=["plugins", "myplugin"], url_name="index"
        ),
    )
    monkeypatch.setattr(
        mw,
        "_attach_event",
        lambda req, url: setattr(req, "event", SimpleNamespace(plugin_list=[])),
    )
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)
    monkeypatch.setattr(
        event_mod.apps,
        "get_app_config",
        lambda plugin: SimpleNamespace(
            PretalxPluginMeta=SimpleNamespace(visible=True)
        ),
    )

    with pytest.raises(Http404):
        mw(request)


def test_call_orga_url_early_response_updates_csp(monkeypatch):
    mw = event_mod.EventMiddleware(lambda req: HttpResponse("ok"))
    request = _make_request("/orga/event/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(namespaces=["orga"], url_name="event.index"),
    )
    monkeypatch.setattr(mw, "_attach_event", lambda req, url: None)
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)
    orga_resp = HttpResponse("login", status=302)
    monkeypatch.setattr(mw, "_handle_orga_url", lambda req, url: orga_resp)
    csp_calls = []
    monkeypatch.setattr(
        mw, "_update_csp", lambda req, resp: csp_calls.append(resp) or resp
    )

    result = mw(request)

    assert result is orga_resp
    assert csp_calls == [orga_resp]


def test_call_orga_url_none_with_event_scope_and_exempt_cors(monkeypatch):
    resp = HttpResponse("ok")
    mw = event_mod.EventMiddleware(lambda req: resp)
    request = _make_request("/e/schedule/export/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(
            namespaces=["orga", "agenda"], url_name="export"
        ),
    )
    ev = SimpleNamespace(plugin_list=["myplugin"])
    monkeypatch.setattr(
        mw, "_attach_event", lambda req, url: setattr(req, "event", ev)
    )
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)
    monkeypatch.setattr(mw, "_handle_orga_url", lambda req, url: None)
    scoped = []
    monkeypatch.setattr(
        event_mod, "scope", lambda **kwargs: scoped.append(kwargs) or nullcontext()
    )

    result = mw(request)

    assert result is resp
    assert scoped == [{"event": ev}]
    assert result["Access-Control-Allow-Origin"] == "*"


def test_call_plugin_visible_and_non_exempt_preserves_existing_cors(monkeypatch):
    resp = HttpResponse("ok")
    resp["Access-Control-Allow-Origin"] = "https://custom.example"
    mw = event_mod.EventMiddleware(lambda req: resp)
    request = _make_request("/api/events/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(
            namespaces=["plugins", "myplugin"], url_name="api"
        ),
    )
    ev = SimpleNamespace(plugin_list=["myplugin"])
    monkeypatch.setattr(
        mw, "_attach_event", lambda req, url: setattr(req, "event", ev)
    )
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)
    monkeypatch.setattr(
        event_mod.apps,
        "get_app_config",
        lambda plugin: SimpleNamespace(
            PretalxPluginMeta=SimpleNamespace(visible=True)
        ),
    )
    monkeypatch.setattr(event_mod, "scope", lambda **kwargs: nullcontext())

    result = mw(request)

    assert result["Access-Control-Allow-Origin"] == "https://custom.example"


def test_call_without_event_and_non_orga_calls_get_response_directly(monkeypatch):
    resp = HttpResponse("plain")
    mw = event_mod.EventMiddleware(lambda req: resp)
    request = _make_request("/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(namespaces=[], url_name="index"),
    )
    monkeypatch.setattr(mw, "_attach_event", lambda req, url: None)
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)

    result = mw(request)

    assert result is resp
    assert "Access-Control-Allow-Origin" not in result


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
