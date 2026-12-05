import pytest
from django.test import RequestFactory

from pretalx.common.middleware import locale as locale_mod

pytestmark = pytest.mark.unit


def test_get_language_from_query_returns_none_without_param():
    request = RequestFactory().get("/")

    assert locale_mod.get_language_from_query(request, ["en", "de"]) is None


def test_get_language_from_query_exact_supported_match_sets_cookie(settings):
    request = RequestFactory().get("/?lang=DE")

    result = locale_mod.get_language_from_query(request, ["en", "de"])

    assert result == "de"
    assert request.COOKIES[settings.LANGUAGE_COOKIE_NAME] == "de"


def test_get_language_from_query_falls_back_to_prefix_match(monkeypatch, settings):
    monkeypatch.setattr(locale_mod, "validate_language", lambda val, sup: None)
    request = RequestFactory().get("/?lang=de-at")

    result = locale_mod.get_language_from_query(request, ["en", "de-ch"])

    assert result == "de-ch"
    assert request.COOKIES[settings.LANGUAGE_COOKIE_NAME] == "de-ch"


def test_get_language_from_query_unsupported_returns_none(monkeypatch, settings):
    monkeypatch.setattr(locale_mod, "validate_language", lambda val, sup: None)
    request = RequestFactory().get("/?lang=fr")

    result = locale_mod.get_language_from_query(request, ["en", "de"])

    assert result is None
    assert settings.LANGUAGE_COOKIE_NAME not in request.COOKIES
