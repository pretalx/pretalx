# U031 (EventMiddleware.__call__) — Bộ test Hộp trắng (C2)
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
