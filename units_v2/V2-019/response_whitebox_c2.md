# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-019` (`EventMiddleware.__call__`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/middleware/event.py` (dòng 59–112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_019_EventMiddleware___call.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 18`, `E = 25`, `V(G) = 9`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-019-WB-01 | `START → 1 → 3 → 4 → EXIT` | L77→L78 (Đúng) |
| P2 | V2-019-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L77→L80 (Sai); L82→L88 (Đúng); L91→L92 (Đúng) |
| P3 | V2-019-WB-03 | `START → 1 → 3 → 5 → 8 → 9 → 10 → EXIT` | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L103 (Đúng) |
| P4 | V2-019-WB-04 | `START → 1 → 3 → 5 → 8 → 9 → 11 → 12 → 14 → 15 → 16 → EXIT` | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L104 (Sai); L104→L105 (Đúng); L110→L111 (Đúng) |
| P5 | V2-019-WB-05 | `START → 1 → 3 → 5 → 6 → 8 → 11 → 12 → 14 → 16 → EXIT` | L77→L80 (Sai); L82→L88 (Đúng); L91→L94 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L110→L112 (Sai) |
| P6 | V2-019-WB-06 | `START → 1 → 3 → 5 → 8 → 11 → 13 → 14 → 16 → EXIT` | L77→L80 (Sai); L82→L94 (Sai); L100→L104 (Sai); L104→L108 (Sai); L110→L112 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-019-WB-01 | P1 | `test_call_returns_early_on_domain_redirect` | mw = event_mod.EventMiddleware(lambda req: HttpResponse('ok')); request = _make_request('/event/'); early_resp = HttpResponse('redirect', status=302) | assert mw(request) is early_resp | L77→L78 (Đúng) | Pass |
| V2-019-WB-02 | P2 | `test_call_plugin_visibility_check_raises_404_when_not_in_event_plugins` | mw = event_mod.EventMiddleware(lambda req: HttpResponse('ok')); request = _make_request('/e/p/myplugin/'); mw(request) | Ném ngoại lệ (pytest.raises(Http404)) | L77→L80 (Sai); L82→L88 (Đúng); L91→L92 (Đúng) | Pass |
| V2-019-WB-03 | P3 | `test_call_orga_url_early_response_updates_csp` | mw = event_mod.EventMiddleware(lambda req: HttpResponse('ok')); request = _make_request('/orga/event/'); orga_resp = HttpResponse('login', status=302) (+2 thiết lập) | assert result is orga_resp; assert csp_calls == [orga_resp] | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L103 (Đúng) | Pass |
| V2-019-WB-04 | P4 | `test_call_orga_url_none_with_event_scope_and_exempt_cors` | resp = HttpResponse('ok'); mw = event_mod.EventMiddleware(lambda req: resp); request = _make_request('/e/schedule/export/') (+3 thiết lập) | assert result is resp; assert scoped == [{'event': ev}]; assert result['Access-Control-Allow-Origin'] == '*' | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L104 (Sai); L104→L105 (Đúng); L110→L111 (Đúng) | Pass |
| V2-019-WB-05 | P5 | `test_call_plugin_visible_and_non_exempt_preserves_existing_cors` | resp = HttpResponse('ok'); resp['Access-Control-Allow-Origin'] = 'https://custom.example'; mw = event_mod.EventMiddleware(lambda req: resp) (+3 thiết lập) | assert result['Access-Control-Allow-Origin'] == 'https://custom.example' | L77→L80 (Sai); L82→L88 (Đúng); L91→L94 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L110→L112 (Sai) | Pass |
| V2-019-WB-06 | P6 | `test_call_without_event_and_non_orga_calls_get_response_directly` | resp = HttpResponse('plain'); mw = event_mod.EventMiddleware(lambda req: resp); request = _make_request('/') (+1 thiết lập) | assert result is resp; assert 'Access-Control-Allow-Origin' not in result | L77→L80 (Sai); L82→L94 (Sai); L100→L104 (Sai); L104→L108 (Sai); L110→L112 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_019_EventMiddleware___call.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_019_EventMiddleware___call.py
# U031 (EventMiddleware.__call__) — Bộ test Hộp trắng (C2)
from contextlib import nullcontext
from types import SimpleNamespace
import pytest
from django.core.exceptions import DisallowedHost
from django.http import Http404, HttpResponse
from django.test import RequestFactory
from django.urls import Resolver404
from pretalx.common.middleware import event as event_mod


pytestmark = pytest.mark.unit

def _make_request(path="/", host="pretalx.example.com", scheme="https"):
    request = RequestFactory().get(path, HTTP_HOST=host, secure=(scheme == "https"))
    request.user = SimpleNamespace(is_authenticated=False, timezone="UTC")
    return request


def test_call_returns_early_on_domain_redirect(monkeypatch):
    mw = event_mod.EventMiddleware(lambda req: HttpResponse("ok"))
    request = _make_request("/event/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(namespaces=[], url_name="event.index"),
    )
    monkeypatch.setattr(mw, "_attach_event", lambda req, url: None)
    early_resp = HttpResponse("redirect", status=302)
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: early_resp)

    assert mw(request) is early_resp


def test_call_plugin_visibility_check_raises_404_when_not_in_event_plugins(
    monkeypatch,
):
    mw = event_mod.EventMiddleware(lambda req: HttpResponse("ok"))
    request = _make_request("/e/p/myplugin/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(
            namespaces=["plugins", "myplugin"], url_name="index"
        ),
    )
    monkeypatch.setattr(
        mw,
        "_attach_event",
        lambda req, url: setattr(req, "event", SimpleNamespace(plugin_list=[])),
    )
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)
    monkeypatch.setattr(
        event_mod.apps,
        "get_app_config",
        lambda plugin: SimpleNamespace(
            PretalxPluginMeta=SimpleNamespace(visible=True)
        ),
    )

    with pytest.raises(Http404):
        mw(request)


def test_call_orga_url_early_response_updates_csp(monkeypatch):
    mw = event_mod.EventMiddleware(lambda req: HttpResponse("ok"))
    request = _make_request("/orga/event/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(namespaces=["orga"], url_name="event.index"),
    )
    monkeypatch.setattr(mw, "_attach_event", lambda req, url: None)
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)
    orga_resp = HttpResponse("login", status=302)
    monkeypatch.setattr(mw, "_handle_orga_url", lambda req, url: orga_resp)
    csp_calls = []
    monkeypatch.setattr(
        mw, "_update_csp", lambda req, resp: csp_calls.append(resp) or resp
    )

    result = mw(request)

    assert result is orga_resp
    assert csp_calls == [orga_resp]


def test_call_orga_url_none_with_event_scope_and_exempt_cors(monkeypatch):
    resp = HttpResponse("ok")
    mw = event_mod.EventMiddleware(lambda req: resp)
    request = _make_request("/e/schedule/export/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(
            namespaces=["orga", "agenda"], url_name="export"
        ),
    )
    ev = SimpleNamespace(plugin_list=["myplugin"])
    monkeypatch.setattr(
        mw, "_attach_event", lambda req, url: setattr(req, "event", ev)
    )
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)
    monkeypatch.setattr(mw, "_handle_orga_url", lambda req, url: None)
    scoped = []
    monkeypatch.setattr(
        event_mod, "scope", lambda **kwargs: scoped.append(kwargs) or nullcontext()
    )

    result = mw(request)

    assert result is resp
    assert scoped == [{"event": ev}]
    assert result["Access-Control-Allow-Origin"] == "*"


def test_call_plugin_visible_and_non_exempt_preserves_existing_cors(monkeypatch):
    resp = HttpResponse("ok")
    resp["Access-Control-Allow-Origin"] = "https://custom.example"
    mw = event_mod.EventMiddleware(lambda req: resp)
    request = _make_request("/api/events/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(
            namespaces=["plugins", "myplugin"], url_name="api"
        ),
    )
    ev = SimpleNamespace(plugin_list=["myplugin"])
    monkeypatch.setattr(
        mw, "_attach_event", lambda req, url: setattr(req, "event", ev)
    )
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)
    monkeypatch.setattr(
        event_mod.apps,
        "get_app_config",
        lambda plugin: SimpleNamespace(
            PretalxPluginMeta=SimpleNamespace(visible=True)
        ),
    )
    monkeypatch.setattr(event_mod, "scope", lambda **kwargs: nullcontext())

    result = mw(request)

    assert result["Access-Control-Allow-Origin"] == "https://custom.example"


def test_call_without_event_and_non_orga_calls_get_response_directly(monkeypatch):
    resp = HttpResponse("plain")
    mw = event_mod.EventMiddleware(lambda req: resp)
    request = _make_request("/")
    monkeypatch.setattr(
        event_mod,
        "resolve",
        lambda path: SimpleNamespace(namespaces=[], url_name="index"),
    )
    monkeypatch.setattr(mw, "_attach_event", lambda req, url: None)
    monkeypatch.setattr(mw, "_handle_domain", lambda req, url, host: None)
    monkeypatch.setattr(mw, "_select_locale", lambda req: None)

    result = mw(request)

    assert result is resp
    assert "Access-Control-Allow-Origin" not in result
```
