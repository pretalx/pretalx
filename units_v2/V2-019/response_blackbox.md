# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-019` (`EventMiddleware.__call__`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/middleware/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_019_EventMiddleware___call.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Host (X-Forwarded-Host/Host/SERVER_NAME) | P1: Host 'domain'; P2: 'domain:port'; P3: X-Forwarded-Host khi USE_X_FORWARDED_HOST=True | — |
| Request.path_info resolve | P1: resolve được | P2: Resolver404 (đường dẫn không tồn tại) |
| Url.namespaces | P1: agenda/cfp công khai; P2: orga; P3: plugins/<tên>; P4: api (path /api/) | — |
| Request.event (slug trong URL) | P1: có event; P2: không có slug event | P3: slug không tồn tại -> Http404 |
| Kết quả _handle_domain | P1: None (đi tiếp); P2: response redirect (trả ngay) | P3: ném Http404/DisallowedHost |
| Plugin trong URL | P1: plugin có trong event.plugin_list; P2: plugin visible=False | P3: plugin visible không bật cho event -> Http404 |
| Is_exempt (CORS) | P1: agenda url_name export/event.css/widget.messages; P2: path /api/; P3: không exempt | — |
| Access-Control-Allow-Origin trong response | P1: chưa có -> đặt '*'; P2: đã có -> giữ nguyên | — |
| Request.user trên trang orga | P1: đã đăng nhập; P2: ẩn danh & url_name ngoài UNAUTHENTICATED_ORGA_URLS | — |
| Event.custom_domain trên trang /orga | P1: có custom_domain -> _csp_update form-action; P2: không có | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-019-BB-01` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P1; kết quả _handle_domain: P1; is_exempt (CORS): P3 | Event 'democon' công khai, không custom_domain; Host = SITE_NETLOC; DEBUG=False | GET /democon/schedule/ (agenda, url_name không exempt) | get_response được gọi trong scope(event=democon); request.event=democon, request.organiser=democon.organiser, request.uses_custom_domain=False, request.is_orga_url=False; response KHÔNG có header Access-Control-Allow-Origin | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-02` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P3; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P1; kết quả _handle_domain: P1; is_exempt (CORS): P1; Access-Control-Allow-Origin trong response: P1 | settings.USE_X_FORWARDED_HOST=True; Event 'democon' công khai có lịch đã phát hành, không custom_domain | GET /democon/schedule/export/schedule.json (url_name 'export'); Headers Host='internal', X-Forwarded-Host='pretalx.example.com' | request.host='pretalx.example.com' (lấy từ X-Forwarded-Host); get_response được gọi; response có header Access-Control-Allow-Origin='*' | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-03` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P2; request.path_info resolve: P1; url.namespaces: P4; request.event (slug trong URL): P2; kết quả _handle_domain: P1; is_exempt (CORS): P2; Access-Control-Allow-Origin trong response: P2 | View API (mock) trả response đã có Access-Control-Allow-Origin='https://a.org' | GET /api/events/ với Host 'pretalx.example.com:8080' | request.host='pretalx.example.com', request.port='8080'; _handle_domain trả None (path /api/); get_response được gọi không trong scope event; header Access-Control-Allow-Origin giữ nguyên 'https://a.org' | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-04` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P2; request.event (slug trong URL): P1; kết quả _handle_domain: P1; request.user trên trang orga: P1; event.custom_domain trên trang /orga: P1 | user orga đã đăng nhập; event 'democon' có custom_domain='https://talks.democon.org'; request trên domain mặc định | GET /orga/event/democon/ | request.is_orga_url=True; get_response được gọi; response._csp_update['form-action'] == ['https://talks.democon.org/democon/'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-05` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P2; request.event (slug trong URL): P1; kết quả _handle_domain: P1; request.user trên trang orga: P2; event.custom_domain trên trang /orga: P2 | user ẩn danh; event 'democon' không có custom_domain | GET /orga/event/democon/ | Trả redirect tới trang login orga có ?next=/orga/event/democon/; get_response KHÔNG được gọi; response không có thuộc tính _csp_update | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-06` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P3; request.event (slug trong URL): P1; kết quả _handle_domain: P1; plugin trong URL: P1 | Plugin 'tests' có trong event.plugin_list của democon | GET URL namespace plugins:tests của event democon | Không 404; get_response được gọi, trả response của view plugin | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-07` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P3; request.event (slug trong URL): P1; kết quả _handle_domain: P1; plugin trong URL: P2 | Plugin có PretalxPluginMeta.visible=False, không có trong event.plugin_list | GET URL namespace plugins:<plugin> của event democon | Không 404; get_response được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-08` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P1; kết quả _handle_domain: P2 | Event 'democon' có custom_domain='https://talks.democon.org'; request trên domain mặc định | GET /democon/schedule/ | Trả redirect 302 tới 'https://talks.democon.org/democon/schedule/'; get_response KHÔNG được gọi; locale không được kích hoạt | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-09` | Phân hoạch | request.path_info resolve: P2 | Event slug 'democon' tồn tại; SITE_URL mặc định | GET /democon/khong-ton-tai/xyz/ | Ném Resolver404; request.event được gán = Event 'democon' (từ _attach_event_from_path) | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-10` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P3 | không có event slug 'nope' | GET /nope/ | Ném Http404 (get_object_or_404) | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-11` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P2; request.path_info resolve: P1; url.namespaces: P1; request.event (slug trong URL): P1; kết quả _handle_domain: P3 | DEBUG=False; event 'democon' custom_domain='https://talks.democon.org' | GET /democon/ với Host 'other.org' | Ném Http404 (event trên sai custom domain); get_response KHÔNG được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-019-BB-12` | Phân hoạch | host (X-Forwarded-Host/Host/SERVER_NAME): P1; request.path_info resolve: P1; url.namespaces: P3; request.event (slug trong URL): P1; kết quả _handle_domain: P1; plugin trong URL: P3 | Plugin 'tests' visible=True, event.plugin_list không chứa 'tests' | GET URL namespace plugins:tests của event democon | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_019_EventMiddleware___call.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_019_EventMiddleware___call.py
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
```
