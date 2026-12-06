# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-042` (`ScheduleView.get`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 143–172)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_042_ScheduleView_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **10 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-042-WB-01 | `START → 1 → 3 → 4 → EXIT` | L151→L152 (Đúng) |
| P2 | V2-042-WB-02 | `START → 1 → 3 → 4 → EXIT` | L151→L152 (Đúng) |
| P3 | V2-042-WB-03 | `START → 1 → 3 → 4 → EXIT` | L151→L152 (Đúng) |
| P4 | V2-042-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L159 (Đúng) |
| P5 | V2-042-WB-05 | `START → 1 → 2 → EXIT` | — |
| P6 | V2-042-WB-06 | `START → 1 → 3 → 5 → 6 → EXIT` | L151→L155 (Sai); L155→L156 (Đúng) |
| P7 | V2-042-WB-07 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 11 → 10 → 13 → EXIT ; START → 1 → 3 → 5 → 7 → 9 → 10 → 11 → 12 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L165→L172 (thoát vòng lặp); L166→L165 (Sai) |
| P8 | V2-042-WB-08 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 11 → 12 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L167 (Đúng) |
| P9 | V2-042-WB-09 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 11 → 12 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L167 (Đúng) |
| P10 | V2-042-WB-10 | `START → 1 → 3 → 5 → 7 → 9 → 10 → 11 → 10 → 11 → 12 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L165 (Sai); L166→L167 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-042-WB-01 | P1 | `test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[None]` | Tham số (accept_header) = None; view, calls = _make_schedule_view(monkeypatch); headers = {'HTTP_ACCEPT': accept_header} if accept_header is not None else {}; request = RequestFactory().get('/schedule/', **headers) (+1 … | assert result == 'text-response'; assert calls == [('text', {'version': 'v1'})] | L151→L152 (Đúng) | Pass |
| V2-042-WB-02 | P2 | `test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[]` | view, calls = _make_schedule_view(monkeypatch); headers = {'HTTP_ACCEPT': accept_header} if accept_header is not None else {}; request = RequestFactory().get('/schedule/', **headers) (+1 thiết lập) | assert result == 'text-response'; assert calls == [('text', {'version': 'v1'})] | L151→L152 (Đúng) | Pass |
| V2-042-WB-03 | P3 | `test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[ */* ]` | Tham số (accept_header) = ' */* '; view, calls = _make_schedule_view(monkeypatch); headers = {'HTTP_ACCEPT': accept_header} if accept_header is not None else {}; request = RequestFactory().get('/schedule/', **headers) (… | assert result == 'text-response'; assert calls == [('text', {'version': 'v1'})] | L151→L152 (Đúng) | Pass |
| V2-042-WB-04 | P4 | `test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[text/plain]` | Tham số (accept_header) = 'text/plain'; view, calls = _make_schedule_view(monkeypatch); headers = {'HTTP_ACCEPT': accept_header} if accept_header is not None else {}; request = RequestFactory().get('/schedule/', **heade… | assert result == 'text-response'; assert calls == [('text', {'version': 'v1'})] | L151→L155 (Sai); L155→L158 (Sai); L158→L159 (Đúng) | Pass |
| V2-042-WB-05 | P5 | `test_schedule_view_get_delegates_to_super_for_export_html_or_fallback[True-text/plain]` | Tham số (is_html_export, accept_header) = (True, 'text/plain'); view, calls = _make_schedule_view(monkeypatch); view.is_html_export = is_html_export; request = RequestFactory().get('/schedule/', HTTP_ACCEPT=accept_heade… | assert result == 'html-response'; assert calls == [('html', {'page': '1'})] | — | Pass |
| V2-042-WB-06 | P6 | `test_schedule_view_get_delegates_to_super_for_export_html_or_fallback[False-text/html]` | Tham số (is_html_export, accept_header) = (False, 'text/html'); view, calls = _make_schedule_view(monkeypatch); view.is_html_export = is_html_export; request = RequestFactory().get('/schedule/', HTTP_ACCEPT=accept_heade… | assert result == 'html-response'; assert calls == [('html', {'page': '1'})] | L151→L155 (Sai); L155→L156 (Đúng) | Pass |
| V2-042-WB-07 | P7 | `test_schedule_view_get_delegates_to_super_for_export_html_or_fallback[False-application/octet-stream]` | Tham số (is_html_export, accept_header) = (False, 'application/octet-stream'); view, calls = _make_schedule_view(monkeypatch); view.is_html_export = is_html_export; request = RequestFactory().get('/schedule/', HTTP_ACCE… | assert result == 'html-response'; assert calls == [('html', {'page': '1'})] | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L165→L172 (thoát vòng lặp); L166→L165 (Sai) | Pass |
| V2-042-WB-08 | P8 | `test_schedule_view_get_redirects_for_export_accept_headers[application/xml-https://example.com/schedule.xml]` | Tham số (accept_header, expected_url) = ('application/xml', 'https://example.com/schedule.xml'); view, calls = _make_schedule_view(monkeypatch); request = RequestFactory().get('/schedule/', HTTP_ACCEPT=accept_header); r… | assert response.status_code == 303; assert response['Location'] == expected_url; assert calls == [] | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L167 (Đúng) | Pass |
| V2-042-WB-09 | P9 | `test_schedule_view_get_redirects_for_export_accept_headers[text/xml-https://example.com/schedule.xml]` | Tham số (accept_header, expected_url) = ('text/xml', 'https://example.com/schedule.xml'); view, calls = _make_schedule_view(monkeypatch); request = RequestFactory().get('/schedule/', HTTP_ACCEPT=accept_header); response… | assert response.status_code == 303; assert response['Location'] == expected_url; assert calls == [] | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L167 (Đúng) | Pass |
| V2-042-WB-10 | P10 | `test_schedule_view_get_redirects_for_export_accept_headers[application/json-https://example.com/schedule.json]` | Tham số (accept_header, expected_url) = ('application/json', 'https://example.com/schedule.json'); view, calls = _make_schedule_view(monkeypatch); request = RequestFactory().get('/schedule/', HTTP_ACCEPT=accept_header);… | assert response.status_code == 303; assert response['Location'] == expected_url; assert calls == [] | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L165 (Sai); L166→L167 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_042_ScheduleView_get.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_042_ScheduleView_get.py
# U102 (ScheduleView.get) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from django.views.generic import TemplateView
from pretalx.agenda.views.schedule import ScheduleMixin, ScheduleView


pytestmark = pytest.mark.unit

class _DummyScheduleQuery:
    def __init__(self, result=None, error=None):
        self._result = result
        self._error = error
        self.filter_kwargs = None
        self.selected_related = None

    def filter(self, **kwargs):
        self.filter_kwargs = kwargs
        if self._error is not None:
            raise self._error
        return self

    def select_related(self, *fields):
        self.selected_related = fields
        return self

    def first(self):
        return self._result

def _make_mixin(version=None, schedules_query=None, current_schedule=None):
    event = SimpleNamespace(
        schedules=schedules_query or _DummyScheduleQuery(),
        current_schedule=current_schedule,
    )
    mixin = ScheduleMixin()
    mixin.kwargs = {"version": version} if version is not None else {}
    mixin.request = SimpleNamespace(event=event)
    return mixin, event

def _make_schedule_view(monkeypatch):
    calls = []
    view = ScheduleView()
    urls = SimpleNamespace(
        frab_xml=SimpleNamespace(full=lambda: "https://example.com/schedule.xml"),
        frab_json=SimpleNamespace(full=lambda: "https://example.com/schedule.json"),
    )
    view.request = SimpleNamespace(event=SimpleNamespace(urls=urls))

    def fake_template_get(self, request, **kwargs):
        calls.append(("html", kwargs))
        return "html-response"

    def fake_get_text(request, **kwargs):
        calls.append(("text", kwargs))
        return "text-response"

    monkeypatch.setattr(TemplateView, "get", fake_template_get)
    monkeypatch.setattr(view, "get_text", fake_get_text)
    return view, calls


@pytest.mark.parametrize(
    "accept_header",
    (None, "", " */* ", "text/plain"),
)
def test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept(
    monkeypatch, accept_header
):
    view, calls = _make_schedule_view(monkeypatch)
    headers = {"HTTP_ACCEPT": accept_header} if accept_header is not None else {}
    request = RequestFactory().get("/schedule/", **headers)

    result = view.get(request, version="v1")

    assert result == "text-response"
    assert calls == [("text", {"version": "v1"})]


@pytest.mark.parametrize(
    ("is_html_export", "accept_header"),
    (
        (True, "text/plain"),
        (False, "text/html"),
        (False, "application/octet-stream"),
    ),
)
def test_schedule_view_get_delegates_to_super_for_export_html_or_fallback(
    monkeypatch, is_html_export, accept_header
):
    view, calls = _make_schedule_view(monkeypatch)
    view.is_html_export = is_html_export
    request = RequestFactory().get("/schedule/", HTTP_ACCEPT=accept_header)

    result = view.get(request, page="1")

    assert result == "html-response"
    assert calls == [("html", {"page": "1"})]


@pytest.mark.parametrize(
    ("accept_header", "expected_url"),
    (
        ("application/xml", "https://example.com/schedule.xml"),
        ("text/xml", "https://example.com/schedule.xml"),
        ("application/json", "https://example.com/schedule.json"),
    ),
)
def test_schedule_view_get_redirects_for_export_accept_headers(
    monkeypatch, accept_header, expected_url
):
    view, calls = _make_schedule_view(monkeypatch)
    request = RequestFactory().get("/schedule/", HTTP_ACCEPT=accept_header)

    response = view.get(request)

    assert response.status_code == 303
    assert response["Location"] == expected_url
    assert calls == []
```
