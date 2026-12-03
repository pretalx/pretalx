import datetime as dt
from types import SimpleNamespace

import pytest
from django.conf import settings
from django.test import RequestFactory

from pretalx.cfp.views import locale as locale_view

pytestmark = pytest.mark.unit


def _make_request(url, *, authenticated=False, event=None, profile=None):
    request = RequestFactory().get(url)
    saved = {"user": 0, "profile_fields": None}

    def save_user():
        saved["user"] += 1

    def get_speaker(ev, create=False):
        assert ev is event
        assert create is False
        return profile

    if profile is not None:

        def save_profile(update_fields=None):
            saved["profile_fields"] = update_fields

        profile.save = save_profile

    request.user = SimpleNamespace(
        is_authenticated=authenticated,
        locale=None,
        save=save_user,
        get_speaker=get_speaker,
    )
    if event is not None:
        request.event = event
    return request, saved


def test_locale_set_get_ignores_invalid_locale(monkeypatch):
    monkeypatch.setattr(
        locale_view, "get_next_url", lambda req, omit_params=None: "/next/"
    )
    request, saved = _make_request("/?locale=xx", authenticated=True)

    resp = locale_view.LocaleSet().get(request)

    assert resp.status_code == 302
    assert resp["Location"] == "/next/"
    assert settings.LANGUAGE_COOKIE_NAME not in resp.cookies
    assert saved["user"] == 0


def test_locale_set_get_sets_cookie_for_anonymous_user(monkeypatch):
    monkeypatch.setattr(locale_view, "get_next_url", lambda req, omit_params=None: None)
    valid_locale = settings.LANGUAGES[0][0]
    request, saved = _make_request(f"/?locale={valid_locale}", authenticated=False)

    resp = locale_view.LocaleSet().get(request)

    assert resp.status_code == 302
    assert resp["Location"] == "/"
    assert resp.cookies[settings.LANGUAGE_COOKIE_NAME].value == valid_locale
    assert saved["user"] == 0


def test_locale_set_get_updates_authenticated_user_without_event(monkeypatch):
    monkeypatch.setattr(
        locale_view, "get_next_url", lambda req, omit_params=None: "/profile/"
    )
    valid_locale = settings.LANGUAGES[0][0]
    request, saved = _make_request(
        f"/?locale={valid_locale}", authenticated=True, event=None
    )

    resp = locale_view.LocaleSet().get(request)

    assert resp.status_code == 302
    assert request.user.locale == valid_locale
    assert saved["user"] == 1
    assert saved["profile_fields"] is None


def test_locale_set_get_updates_authenticated_user_without_speaker_profile(
    monkeypatch,
):
    monkeypatch.setattr(
        locale_view, "get_next_url", lambda req, omit_params=None: "/profile/"
    )
    valid_locale = settings.LANGUAGES[0][0]
    event = SimpleNamespace(slug="ev")
    request, saved = _make_request(
        f"/?locale={valid_locale}", authenticated=True, event=event, profile=None
    )

    resp = locale_view.LocaleSet().get(request)

    assert resp.status_code == 302
    assert request.user.locale == valid_locale
    assert saved["user"] == 1
    assert saved["profile_fields"] is None


def test_locale_set_get_updates_speaker_profile_and_uses_fallback_utc(monkeypatch):
    monkeypatch.setattr(
        locale_view, "get_next_url", lambda req, omit_params=None: "/event/"
    )
    monkeypatch.setattr(
        locale_view,
        "dt",
        SimpleNamespace(
            timedelta=dt.timedelta,
            datetime=SimpleNamespace(utcnow=lambda: dt.datetime(2026, 1, 1, 0, 0, 0)),
        ),
    )
    valid_locale = settings.LANGUAGES[0][0]
    event = SimpleNamespace(slug="ev")
    profile = SimpleNamespace(locale=None)
    request, saved = _make_request(
        f"/?locale={valid_locale}", authenticated=True, event=event, profile=profile
    )

    resp = locale_view.LocaleSet().get(request)

    assert resp.status_code == 302
    assert request.user.locale == valid_locale
    assert profile.locale == valid_locale
    assert saved["user"] == 1
    assert saved["profile_fields"] == ["locale"]
    assert resp.cookies[settings.LANGUAGE_COOKIE_NAME].value == valid_locale
