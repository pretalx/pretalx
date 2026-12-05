# U089 (EventMiddleware._handle_domain) — Bộ test Phân hoạch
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


@pytest.mark.parametrize(
    "path, host",
    [("/robots.txt", "unknown.org"), ("/api/events/", "unknown.org")],
    ids=["U089-BB-01", "U089-BB-02"],
)
@override_settings(
    SITE_URL="https://pretalx.example.com", SITE_NETLOC="pretalx.example.com", DEBUG=False
)
def test_handle_domain_exempt_paths(path, host):
    req = _setup_host(make_request(None, path=path), host)
    mw = EventMiddleware(lambda r: HttpResponse())
    assert mw._handle_domain(req, resolve(path), host) is None
    assert req.uses_custom_domain is False


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=True)
def test_U089_BB_03():
    req = _setup_host(make_request(None, path="/"), "localhost:8000")
    mw = EventMiddleware(lambda r: HttpResponse())
    assert mw._handle_domain(req, resolve("/"), "localhost:8000") is None
    assert req.uses_custom_domain is False


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U089_BB_04():
    event = EventFactory(slug="democon", custom_domain="https://talks.democon.org")
    req = _setup_host(make_request(event, path="/democon/"), "pretalx.example.com")
    mw = EventMiddleware(lambda r: HttpResponse())
    resp = mw._handle_domain(req, resolve("/democon/"), "pretalx.example.com")
    assert req.uses_custom_domain is False
    assert resp.status_code == 302
    assert resp["Location"] == "https://talks.democon.org/democon/"


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U089_BB_05():
    event = EventFactory(
        slug="democon", custom_domain="https://pretalx.example.com:8443"
    )
    req = _setup_host(
        make_request(event, path="/democon/"), "pretalx.example.com:8443"
    )
    mw = EventMiddleware(lambda r: HttpResponse())
    assert mw._handle_domain(req, resolve("/democon/"), "pretalx.example.com:8443") is None
    assert req.uses_custom_domain is True


@override_settings(
    SITE_URL="https://pretalx.example.com", SITE_NETLOC="pretalx.example.com", DEBUG=False
)
def test_U089_BB_06():
    req = _setup_host(make_request(None, path="/orga/me/?x=1"), "talks.democon.org")
    mw = EventMiddleware(lambda r: HttpResponse())
    resp = mw._handle_domain(req, resolve("/orga/me/"), "talks.democon.org")
    assert req.uses_custom_domain is True
    assert resp.status_code == 302
    assert resp["Location"] == "https://pretalx.example.com/orga/me/?x=1"


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U089_BB_07():
    EventFactory(
        slug="old", custom_domain="https://talks.democon.org", is_public=False
    )
    pub = EventFactory(
        slug="pub", custom_domain="https://talks.democon.org", is_public=True
    )
    req = _setup_host(_rf.get("/", secure=True), "talks.democon.org")
    req.event = None
    resp = EventMiddleware(lambda r: HttpResponse())._handle_domain(
        req, resolve("/"), "talks.democon.org"
    )
    assert req.custom_domain_events.count() == 2
    assert resp.status_code == 302
    assert resp["Location"] == pub.urls.base.full()


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U089_BB_08():
    EventFactory(
        slug="priv", custom_domain="https://talks.democon.org", is_public=False
    )
    req = _setup_host(_rf.get("/", secure=True), "talks.democon.org")
    req.event = None
    resp = EventMiddleware(lambda r: HttpResponse())._handle_domain(
        req, resolve("/"), "talks.democon.org"
    )
    assert resp is None
    assert req.custom_domain_events.count() == 1


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U089_BB_09():
    req = _setup_host(make_request(None, path="/"), "unknown.org")
    with pytest.raises(DisallowedHost, match="Unknown host: unknown.org"):
        EventMiddleware(lambda r: HttpResponse())._handle_domain(
            req, resolve("/"), "unknown.org"
        )
    assert req.uses_custom_domain is True
