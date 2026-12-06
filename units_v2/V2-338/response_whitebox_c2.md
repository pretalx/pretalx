# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-338` (`TableExportView.table_picker_form`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/exports.py` (dòng 91–94)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_338_TableExportView_table_picker_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-338-WB-01 | `START → 1 → 2 → EXIT` | L92→L93 (Đúng) |
| P2 | V2-338-WB-02 | `START → 1 → 3 → EXIT` | L92→L94 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-338-WB-01 | P1 | `test_table_export_view_table_picker_form_returns_none_when_table_selected` | view = TableExportView(); view.__dict__['export_table_class'] = object() | assert view.table_picker_form is None | L92→L93 (Đúng) | Pass |
| V2-338-WB-02 | P2 | `test_table_export_view_table_picker_form_returns_form_when_no_table` | captured = {}; view = TableExportView(); view.__dict__['export_table_class'] = None (+1 thiết lập) | assert view.table_picker_form == 'picker-form'; assert captured['choices'] == [('TableA', 'Table A')] | L92→L94 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_338_TableExportView_table_picker_form.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_338_TableExportView_table_picker_form.py
# U374 (TableExportView.table_picker_form) — Bộ test Hộp trắng (C2)
from datetime import UTC, datetime
from types import SimpleNamespace
import pytest
from django.test import RequestFactory
from pretalx.orga.views import exports as export_views
from pretalx.orga.views.exports import (
    ExportDownloadMixin,
    HtmlExportDownloadView,
    TableExportView,
)


pytestmark = pytest.mark.unit

def _make_html_export_view(monkeypatch, cached_file_id=None, cached_file=None):
    cache_ops = []

    class DummyCache:
        def get(self, key):
            cache_ops.append(("get", key))
            return cached_file_id

        def delete(self, key):
            cache_ops.append(("delete", key))

    monkeypatch.setattr(
        export_views.CachedFile.objects,
        "filter",
        lambda **kwargs: SimpleNamespace(first=lambda: cached_file),
    )
    view = HtmlExportDownloadView()
    monkeypatch.setattr(
        view, "_serve_cached_file", lambda req, cf: ("served", cf)
    )
    monkeypatch.setattr(
        view, "handle_async_download", lambda req: "async-download"
    )
    event = SimpleNamespace(cache=DummyCache())
    return view, event, cache_ops


def test_table_export_view_table_picker_form_returns_none_when_table_selected():
    view = TableExportView()
    view.__dict__["export_table_class"] = object()

    assert view.table_picker_form is None


def test_table_export_view_table_picker_form_returns_form_when_no_table(monkeypatch):
    captured = {}

    def fake_form(*, choices):
        captured["choices"] = choices
        return "picker-form"

    monkeypatch.setattr(export_views, "TablePickerForm", fake_form)
    view = TableExportView()
    view.__dict__["export_table_class"] = None
    view.__dict__["export_table_choices"] = [("TableA", "Table A")]

    assert view.table_picker_form == "picker-form"
    assert captured["choices"] == [("TableA", "Table A")]
```
