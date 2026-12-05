# U132 (get_language_from_query) — Bộ test Phân hoạch
import pytest
from django.conf import settings
from django.test import RequestFactory
from pretalx.common.middleware.locale import get_language_from_query


_rf = RequestFactory()


@pytest.mark.parametrize(
    "query, supported, expected",
    [
        ("?lang=DE", ["en", "de"], "de"),
        ("?lang=de-AT", ["en", "de"], "de"),
        ("?lang=pt", ["en", "pt-br"], "pt-br"),
        ("", ["en", "de"], None),
        ("?lang=", ["en", "de"], None),
        ("?lang=xx", ["en", "de"], None),
        ("?lang=en", [], None),
    ],
    ids=[
        "U132-BB-01",
        "U132-BB-02",
        "U132-BB-03",
        "U132-BB-04",
        "U132-BB-05",
        "U132-BB-06",
        "U132-BB-07",
    ],
)
def test_get_language_from_query(query, supported, expected):
    request = _rf.get(f"/{query}")
    result = get_language_from_query(request, supported)
    assert result == expected
    if expected is not None:
        assert request.COOKIES[settings.LANGUAGE_COOKIE_NAME] == expected
    else:
        assert settings.LANGUAGE_COOKIE_NAME not in request.COOKIES
