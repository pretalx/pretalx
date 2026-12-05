from types import SimpleNamespace

import pytest
from django.contrib.sessions.backends.base import UpdateError
from django.http import HttpResponse
from django.test import RequestFactory

from pretalx.common.middleware import domains as domains_mod

pytestmark = pytest.mark.unit


def _make_request(*, session=None, cookies=None, scheme="https"):
    request = RequestFactory().get("/", secure=(scheme == "https"))
    if session is not None:
        request.session = session
    if cookies is not None:
        request.COOKIES = cookies
    return request


def test_process_response_without_session_returns_response():
    mw = domains_mod.SessionMiddleware(lambda req: HttpResponse("ok"))
    request = _make_request()
    response = HttpResponse("ok")

    result = mw.process_response(request, response)

    assert result is response


def test_process_response_deletes_cookie_when_session_empty_and_cookie_present(settings):
    mw = domains_mod.SessionMiddleware(lambda req: HttpResponse("ok"))
    session = SimpleNamespace(
        accessed=False,
        modified=False,
        is_empty=lambda: True,
    )
    request = _make_request(
        session=session, cookies={settings.SESSION_COOKIE_NAME: "abc"}
    )
    response = HttpResponse("ok")

    result = mw.process_response(request, response)

    assert settings.SESSION_COOKIE_NAME in result.cookies
    assert result.cookies[settings.SESSION_COOKIE_NAME]["max-age"] == 0


def test_process_response_accessed_not_modified_patches_vary_only(settings):
    settings.SESSION_SAVE_EVERY_REQUEST = False
    mw = domains_mod.SessionMiddleware(lambda req: HttpResponse("ok"))
    session = SimpleNamespace(
        accessed=True,
        modified=False,
        is_empty=lambda: False,
    )
    request = _make_request(session=session)
    response = HttpResponse("ok")

    result = mw.process_response(request, response)

    assert "Cookie" in result["Vary"]
    assert settings.SESSION_COOKIE_NAME not in result.cookies


def test_process_response_skips_save_on_500_status(settings):
    mw = domains_mod.SessionMiddleware(lambda req: HttpResponse("err", status=500))
    saved = []
    session = SimpleNamespace(
        accessed=False,
        modified=True,
        is_empty=lambda: False,
        get_expire_at_browser_close=lambda: True,
        save=lambda: saved.append(True),
    )
    request = _make_request(session=session)
    response = HttpResponse("err", status=500)

    result = mw.process_response(request, response)

    assert saved == []
    assert settings.SESSION_COOKIE_NAME not in result.cookies


def test_process_response_saves_and_sets_cookie_with_expiry_and_update_error(
    monkeypatch, settings
):
    mw = domains_mod.SessionMiddleware(lambda req: HttpResponse("ok"))
    monkeypatch.setattr(domains_mod, "get_cookie_domain", lambda req: "example.com")
    created = []

    def fake_save():
        raise UpdateError("stale")

    def fake_create():
        created.append(True)
        session.session_key = "new-key"

    session = SimpleNamespace(
        accessed=True,
        modified=True,
        is_empty=lambda: False,
        get_expire_at_browser_close=lambda: False,
        get_expiry_age=lambda: 3600,
        save=fake_save,
        create=fake_create,
        session_key="old-key",
    )
    request = _make_request(session=session)
    response = HttpResponse("ok")

    result = mw.process_response(request, response)

    assert created == [True]
    cookie = result.cookies[settings.SESSION_COOKIE_NAME]
    assert cookie.value == "new-key"
    assert cookie["domain"] == "example.com"
    assert cookie["max-age"] == 3600
    assert cookie["secure"] is True
