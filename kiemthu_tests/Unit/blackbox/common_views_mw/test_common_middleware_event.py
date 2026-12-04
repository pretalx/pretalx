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
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_01():
    event = EventFactory(slug="democon", is_public=True, custom_domain=None)
    req = make_request(None, path="/democon/schedule/", headers={"Host": "pretalx.example.com"})
    captured = {}

    def get_resp(r):
        captured["scope"] = get_scope()
        return HttpResponse("ok")

    resp = EventMiddleware(get_resp)(req)
    assert captured["scope"]["event"] == event
    assert req.event == event
    assert req.organiser == event.organiser
    assert req.uses_custom_domain is False
    assert req.is_orga_url is False
    assert "Access-Control-Allow-Origin" not in resp


@pytest.mark.django_db
@override_settings(
    SITE_NETLOC="pretalx.example.com", USE_X_FORWARDED_HOST=True, DEBUG=False
)
def test_U031_BB_02():
    EventFactory(slug="democon", is_public=True, custom_domain=None)
    req = make_request(
        None,
        path="/democon/schedule/export/schedule.json",
        headers={"Host": "internal", "X-Forwarded-Host": "pretalx.example.com"},
    )
    resp = EventMiddleware(lambda r: HttpResponse("{}", content_type="application/json"))(
        req
    )
    assert req.host == "pretalx.example.com"
    assert resp["Access-Control-Allow-Origin"] == "*"


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_03():
    req = make_request(None, path="/api/events/", headers={"Host": "pretalx.example.com:8080"})
    captured = {}

    def get_resp(r):
        captured["scope"] = get_scope()
        resp = HttpResponse("ok")
        resp["Access-Control-Allow-Origin"] = "https://a.org"
        return resp

    resp = EventMiddleware(get_resp)(req)
    assert req.host == "pretalx.example.com"
    assert req.port == "8080"
    assert captured["scope"].get("event") is None
    assert resp["Access-Control-Allow-Origin"] == "https://a.org"


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_04():
    event = EventFactory(slug="democon", custom_domain="https://talks.democon.org")
    user = make_orga_user(event)
    req = _rf.get("/orga/event/democon/", headers={"Host": "pretalx.example.com"})
    req.user = user
    resp = EventMiddleware(lambda r: HttpResponse("ok"))(req)
    assert req.is_orga_url is True
    assert resp._csp_update["form-action"] == ["https://talks.democon.org/democon/"]


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_05():
    EventFactory(slug="democon", custom_domain=None)
    req = make_request(None, path="/orga/event/democon/", headers={"Host": "pretalx.example.com"})
    get_resp = lambda r: pytest.fail("get_response should not be called")
    resp = EventMiddleware(get_resp)(req)
    assert resp.status_code == 302
    assert "next=/orga/event/democon/" in resp["Location"] or "next=%2Forga%2Fevent%2Fdemocon%2F" in resp["Location"]
    assert not hasattr(resp, "_csp_update")


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_06(mocker):
    EventFactory(slug="democon", plugins="tests")
    match = ResolverMatch(
        func=lambda r: None,
        args=(),
        kwargs={"event": "democon"},
        namespaces=["plugins", "tests"],
        url_name="view",
    )
    mocker.patch("pretalx.common.middleware.event.resolve", return_value=match)
    mocker.patch(
        "pretalx.common.middleware.event.apps.get_app_config",
        return_value=SimpleNamespace(PretalxPluginMeta=SimpleNamespace(visible=True)),
    )
    req = make_request(None, path="/democon/p/tests/", headers={"Host": "pretalx.example.com"})
    resp = EventMiddleware(lambda r: HttpResponse("plugin-ok"))(req)
    assert resp.status_code == 200
    assert resp.content == b"plugin-ok"


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_07(mocker):
    EventFactory(slug="democon", plugins="")
    match = ResolverMatch(
        func=lambda r: None,
        args=(),
        kwargs={"event": "democon"},
        namespaces=["plugins", "hidden_plugin"],
        url_name="view",
    )
    mocker.patch("pretalx.common.middleware.event.resolve", return_value=match)
    mocker.patch(
        "pretalx.common.middleware.event.apps.get_app_config",
        return_value=SimpleNamespace(PretalxPluginMeta=SimpleNamespace(visible=False)),
    )
    req = make_request(None, path="/democon/p/hidden/", headers={"Host": "pretalx.example.com"})
    resp = EventMiddleware(lambda r: HttpResponse("hidden-ok"))(req)
    assert resp.status_code == 200


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_08(mocker):
    EventFactory(slug="democon", custom_domain="https://talks.democon.org", locale="de")
    req = make_request(None, path="/democon/schedule/", headers={"Host": "pretalx.example.com"})
    spy_locale = mocker.spy(EventMiddleware, "_select_locale")
    resp = EventMiddleware(lambda r: pytest.fail("should not call get_response"))(req)
    assert resp.status_code == 302
    assert resp["Location"] == "https://talks.democon.org/democon/schedule/"
    spy_locale.assert_not_called()


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_09():
    event = EventFactory(slug="democon")
    req = make_request(None, path="/democon/khong-ton-tai/xyz/", headers={"Host": "pretalx.example.com"})
    with pytest.raises(Resolver404):
        EventMiddleware(lambda r: HttpResponse())(req)
    assert req.event == event


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_10():
    req = make_request(None, path="/nope/", headers={"Host": "pretalx.example.com"})
    with pytest.raises(Http404):
        EventMiddleware(lambda r: HttpResponse())(req)


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_11():
    EventFactory(slug="democon", custom_domain="https://talks.democon.org")
    req = make_request(None, path="/democon/", headers={"Host": "other.org"})
    with pytest.raises(Http404):
        EventMiddleware(lambda r: pytest.fail("should not call get_response"))(req)


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U031_BB_12(mocker):
    EventFactory(slug="democon", plugins="")
    match = ResolverMatch(
        func=lambda r: None,
        args=(),
        kwargs={"event": "democon"},
        namespaces=["plugins", "tests"],
        url_name="view",
    )
    mocker.patch("pretalx.common.middleware.event.resolve", return_value=match)
    mocker.patch(
        "pretalx.common.middleware.event.apps.get_app_config",
        return_value=SimpleNamespace(PretalxPluginMeta=SimpleNamespace(visible=True)),
    )
    req = make_request(None, path="/democon/p/tests/", headers={"Host": "pretalx.example.com"})
    with pytest.raises(Http404):
        EventMiddleware(lambda r: HttpResponse())(req)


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


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U089_BB_10():
    req = _setup_host(make_request(None, path="/"), "pretalx.example.com")
    resp = EventMiddleware(lambda r: HttpResponse())._handle_domain(
        req, resolve("/"), "pretalx.example.com"
    )
    assert req.uses_custom_domain is False
    assert resp is None


@pytest.mark.django_db
@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_U089_BB_11():
    req = _setup_host(make_request(None, path="/"), "pretalx.example.com:8443")
    with pytest.raises(DisallowedHost, match="Unknown host: pretalx.example.com:8443"):
        EventMiddleware(lambda r: HttpResponse())._handle_domain(
            req, resolve("/"), "pretalx.example.com:8443"
        )
    assert req.uses_custom_domain is True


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
