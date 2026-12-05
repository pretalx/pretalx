# U117 (EventMiddleware._select_locale) — Bộ test Phân hoạch
from types import SimpleNamespace
import pytest
from django.core.exceptions import DisallowedHost
from django.http import Http404, HttpResponse
from django.test import RequestFactory, override_settings
from django.urls import Resolver404, ResolverMatch, resolve
from django.utils import timezone, translation
from django_scopes import get_scope
from pretalx.common.middleware.event import EventMiddleware
from tests.factories import EventFactory, UserFactory
from tests.utils import make_orga_user, make_request


_rf = RequestFactory()

def _setup_host(request, host):
    from django.http.request import split_domain_port

    request.host, request.port = split_domain_port(host)
    request.uses_custom_domain = False
    return request


@pytest.mark.django_db
def test_U117_BB_01():
    event = EventFactory(
        slug="democon", locales="en,de", locale="en", timezone="Europe/Berlin"
    )
    req = make_request(event, path="/democon/?lang=de")
    EventMiddleware(lambda r: HttpResponse())._select_locale(req)
    assert translation.get_language() == "de"
    assert req.LANGUAGE_CODE == "de"
    assert req.timezone == "Europe/Berlin"
    assert timezone.get_current_timezone_name() == "Europe/Berlin"


@pytest.mark.django_db
def test_U117_BB_02():
    user = UserFactory(locale="de", timezone="Asia/Ho_Chi_Minh")
    req = make_request(None, user=user, path="/orga/event/")
    EventMiddleware(lambda r: HttpResponse())._select_locale(req)
    assert req.LANGUAGE_CODE == "de"
    assert req.timezone == "Asia/Ho_Chi_Minh"


@pytest.mark.django_db
def test_U117_BB_03():
    event = EventFactory(slug="democon", locales="en,de", locale="en")
    req = make_request(event, path="/democon/")
    req.COOKIES["pretalx_language"] = "de"
    EventMiddleware(lambda r: HttpResponse())._select_locale(req)
    assert req.LANGUAGE_CODE == "de"


@pytest.mark.django_db
def test_U117_BB_04():
    event = EventFactory(slug="democon", locales="en,de", locale="en")
    req = make_request(
        event, path="/democon/", headers={"Accept-Language": "de-DE,de;q=0.9"}
    )
    EventMiddleware(lambda r: HttpResponse())._select_locale(req)
    assert req.LANGUAGE_CODE == "de"


@pytest.mark.django_db
def test_U117_BB_05():
    event = EventFactory(slug="democon", locales="en,de", locale="de")
    req = make_request(event, path="/democon/")
    EventMiddleware(lambda r: HttpResponse())._select_locale(req)
    assert req.LANGUAGE_CODE == "de"


@override_settings(LANGUAGE_CODE="en", TIME_ZONE="UTC")
def test_U117_BB_06():
    req = make_request(None, path="/")
    EventMiddleware(lambda r: HttpResponse())._select_locale(req)
    assert req.LANGUAGE_CODE == "en"
    assert req.timezone == "UTC"


@pytest.mark.django_db
def test_U117_BB_07():
    event = EventFactory(slug="democon", locales="en,de", locale="en")
    req = make_request(event, path="/democon/?lang=fr")
    EventMiddleware(lambda r: HttpResponse())._select_locale(req)
    assert req.LANGUAGE_CODE == "en"


@pytest.mark.django_db
def test_U117_BB_08():
    event = EventFactory(slug="democon", locales="en", locale="en")
    event.timezone = "Mars/Base"
    req = make_request(event, path="/democon/")
    EventMiddleware(lambda r: HttpResponse())._select_locale(req)
    assert not hasattr(req, "timezone")
