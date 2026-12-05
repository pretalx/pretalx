"""V2-019 (EventMiddleware.__call__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, request] → host (X-Forwarded-Host/Host/SERVER_NAME), request.path_info resolve, Input [self, request] → url.namespaces, request.event (slug trong URL), kết quả _handle_domain, Input [self, request] → plugin trong URL, Input [self, request] → is_exempt (CORS), Access-Control-Allow-Origin trong response, request.user trên trang orga, event.custom_domain trên trang /orga
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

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
