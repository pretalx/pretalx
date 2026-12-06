"""V2-019 (EventMiddleware.__call__) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): Input [self, request] → host (X-Forwarded-Host/Host/SERVER_NAME), request.path_info resolve, Input [self, request] → url.namespaces, request.event (slug trong URL), kết quả _handle_domain, Input [self, request] → plugin trong URL, Input [self, request] → is_exempt (CORS), Access-Control-Allow-Origin trong response, request.user trên trang orga, event.custom_domain trên trang /orga
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest
from django.http import Http404, HttpResponse
from django.test import RequestFactory, override_settings
from django.urls import Resolver404, ResolverMatch
from django_scopes import get_scope

from pretalx.common.middleware import event as event_mod
from pretalx.common.middleware.event import EventMiddleware


_rf = RequestFactory()


class _FakeEventDoesNotExist(Exception):
    pass


class _FakeQuery:
    model = SimpleNamespace(
        DoesNotExist=_FakeEventDoesNotExist,
        _meta=SimpleNamespace(object_name="Event"),
    )

    def __init__(self, items=None):
        self._items = list(items or [])

    def prefetch_related(self, *args):
        return self

    def select_related(self, *args):
        return self

    def annotate(self, **kwargs):
        return self

    def filter(self, **kwargs):
        return self

    def order_by(self, *args):
        return self

    def values(self, *args):
        return self

    def __getitem__(self, item):
        return self

    def clone(self):
        return self

    def get(self, **kwargs):
        slug = (kwargs.get("slug__iexact") or "").lower()
        for ev in self._items:
            if ev.slug.lower() == slug:
                return ev
        raise _FakeEventDoesNotExist(slug)


def _patch_event_store(monkeypatch, *events):
    query = _FakeQuery(events)
    monkeypatch.setattr(
        event_mod,
        "Event",
        SimpleNamespace(DoesNotExist=_FakeEventDoesNotExist, objects=query),
    )
    monkeypatch.setattr(event_mod, "Schedule", SimpleNamespace(objects=_FakeQuery()))
    monkeypatch.setattr(
        event_mod, "SpeakerProfile", SimpleNamespace(objects=_FakeQuery())
    )
    monkeypatch.setattr(
        event_mod, "Submission", SimpleNamespace(all_objects=_FakeQuery())
    )
    monkeypatch.setattr(event_mod, "Subquery", lambda qs, **kw: qs)
    monkeypatch.setattr(event_mod, "Exists", lambda qs, **kw: qs)


def _make_event(
    slug="democon",
    *,
    is_public=True,
    custom_domain=None,
    locale="en",
    plugins=(),
):
    base_url = (
        f"{custom_domain.rstrip('/')}/{slug}/"
        if custom_domain
        else f"https://pretalx.example.com/{slug}/"
    )
    return SimpleNamespace(
        slug=slug,
        organiser=SimpleNamespace(slug="org"),
        is_public=is_public,
        custom_domain=custom_domain,
        locale=locale,
        locales=[locale] if locale == "en" else [locale, "en"],
        timezone="UTC",
        plugin_list=list(plugins),
        urls=SimpleNamespace(base=SimpleNamespace(full=lambda: base_url)),
        orga_urls=SimpleNamespace(
            login=SimpleNamespace(
                full=lambda: f"https://pretalx.example.com/orga/event/{slug}/login/"
            )
        ),
    )


def _make_request(path="/", *, headers=None, user=None):
    req = _rf.get(path, headers=headers or {})
    req.user = user or SimpleNamespace(
        is_authenticated=False, is_anonymous=True, locale=None, timezone="UTC"
    )
    return req


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_01(monkeypatch):
    event = _make_event(slug="democon", is_public=True, custom_domain=None)
    _patch_event_store(monkeypatch, event)
    req = _make_request("/democon/schedule/", headers={"Host": "pretalx.example.com"})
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


@override_settings(
    SITE_NETLOC="pretalx.example.com", USE_X_FORWARDED_HOST=True, DEBUG=False
)
def test_V2_019_BB_02(monkeypatch):
    event = _make_event(slug="democon", is_public=True, custom_domain=None)
    _patch_event_store(monkeypatch, event)
    req = _make_request(
        "/democon/schedule/export/schedule.json",
        headers={"Host": "internal", "X-Forwarded-Host": "pretalx.example.com"},
    )
    resp = EventMiddleware(
        lambda r: HttpResponse("{}", content_type="application/json")
    )(req)
    assert req.host == "pretalx.example.com"
    assert resp["Access-Control-Allow-Origin"] == "*"


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_03(monkeypatch):
    _patch_event_store(monkeypatch)
    req = _make_request("/api/events/", headers={"Host": "pretalx.example.com:8080"})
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


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_04(monkeypatch):
    event = _make_event(slug="democon", custom_domain="https://talks.democon.org")
    _patch_event_store(monkeypatch, event)
    user = SimpleNamespace(
        is_authenticated=True, is_anonymous=False, locale=None, timezone="UTC"
    )
    req = _make_request(
        "/orga/event/democon/", headers={"Host": "pretalx.example.com"}, user=user
    )
    resp = EventMiddleware(lambda r: HttpResponse("ok"))(req)
    assert req.is_orga_url is True
    assert resp._csp_update["form-action"] == ["https://talks.democon.org/democon/"]


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_05(monkeypatch):
    event = _make_event(slug="democon", custom_domain=None)
    _patch_event_store(monkeypatch, event)
    req = _make_request("/orga/event/democon/", headers={"Host": "pretalx.example.com"})
    get_resp = lambda r: pytest.fail("get_response should not be called")
    resp = EventMiddleware(get_resp)(req)
    assert resp.status_code == 302
    assert (
        "next=/orga/event/democon/" in resp["Location"]
        or "next=%2Forga%2Fevent%2Fdemocon%2F" in resp["Location"]
    )
    assert not hasattr(resp, "_csp_update")


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_06(monkeypatch, mocker):
    event = _make_event(slug="democon", plugins=["tests"])
    _patch_event_store(monkeypatch, event)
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
    req = _make_request("/democon/p/tests/", headers={"Host": "pretalx.example.com"})
    resp = EventMiddleware(lambda r: HttpResponse("plugin-ok"))(req)
    assert resp.status_code == 200
    assert resp.content == b"plugin-ok"


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_07(monkeypatch, mocker):
    event = _make_event(slug="democon", plugins=[])
    _patch_event_store(monkeypatch, event)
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
    req = _make_request("/democon/p/hidden/", headers={"Host": "pretalx.example.com"})
    resp = EventMiddleware(lambda r: HttpResponse("hidden-ok"))(req)
    assert resp.status_code == 200


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_08(monkeypatch, mocker):
    event = _make_event(
        slug="democon", custom_domain="https://talks.democon.org", locale="de"
    )
    _patch_event_store(monkeypatch, event)
    req = _make_request("/democon/schedule/", headers={"Host": "pretalx.example.com"})
    spy_locale = mocker.spy(EventMiddleware, "_select_locale")
    resp = EventMiddleware(lambda r: pytest.fail("should not call get_response"))(req)
    assert resp.status_code == 302
    assert resp["Location"] == "https://talks.democon.org/democon/schedule/"
    spy_locale.assert_not_called()


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_09(monkeypatch):
    event = _make_event(slug="democon")
    _patch_event_store(monkeypatch, event)
    req = _make_request(
        "/democon/khong-ton-tai/xyz/", headers={"Host": "pretalx.example.com"}
    )
    with pytest.raises(Resolver404):
        EventMiddleware(lambda r: HttpResponse())(req)
    assert req.event == event


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_10(monkeypatch):
    _patch_event_store(monkeypatch)
    req = _make_request("/nope/", headers={"Host": "pretalx.example.com"})
    with pytest.raises(Http404):
        EventMiddleware(lambda r: HttpResponse())(req)


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_11(monkeypatch):
    event = _make_event(slug="democon", custom_domain="https://talks.democon.org")
    _patch_event_store(monkeypatch, event)
    req = _make_request("/democon/", headers={"Host": "other.org"})
    with pytest.raises(Http404):
        EventMiddleware(lambda r: pytest.fail("should not call get_response"))(req)


@override_settings(SITE_NETLOC="pretalx.example.com", DEBUG=False)
def test_V2_019_BB_12(monkeypatch, mocker):
    event = _make_event(slug="democon", plugins=[])
    _patch_event_store(monkeypatch, event)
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
    req = _make_request("/democon/p/tests/", headers={"Host": "pretalx.example.com"})
    with pytest.raises(Http404):
        EventMiddleware(lambda r: HttpResponse())(req)
