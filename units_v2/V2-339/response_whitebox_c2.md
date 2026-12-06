# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-339` (`HtmlExportTriggerView.post`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/exports.py` (dòng 339–344)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_339_HtmlExportTriggerView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-339-WB-01 | `START → 1 → 3 → EXIT` | L341→L344 (Sai) |
| P2 | V2-339-WB-02 | `START → 1 → 2 → 3 → EXIT` | L341→L342 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-339-WB-01 | P1 | `test_v2_339_c2_branch_false_no_cached_file` | view = HtmlExportTriggerView(); cache_delete = MagicMock(); request = SimpleNamespace(event=SimpleNamespace(cache=SimpleNamespace(get=lambda k: None,… (+2 thiết lập) | assert res.status_code == 302; assert res['Location'] == '/download/'; filter_mock.assert_not_called() (+1 assert) | L341→L344 (Sai) | Pass |
| V2-339-WB-02 | P2 | `test_v2_339_c2_branch_true_cached_file_exists` | view = HtmlExportTriggerView(); cache_delete = MagicMock(); request = SimpleNamespace(event=SimpleNamespace(cache=SimpleNamespace(get=lambda k: 'abc'… (+3 thiết lập) | assert res.status_code == 302; assert res['Location'] == '/download/'; filter_mock.assert_called_once_with(id='abc') (+2 assert) | L341→L342 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_339_HtmlExportTriggerView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_339_HtmlExportTriggerView_post.py
# V2-339 (HtmlExportTriggerView.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import exports as exports_views
from pretalx.orga.views.exports import HtmlExportTriggerView

pytestmark = pytest.mark.unit


def test_v2_339_c2_branch_true_cached_file_exists(monkeypatch):
    """Nhánh C2: L341→L342 (Đúng) - cached_file_id truthy."""
    view = HtmlExportTriggerView()
    cache_delete = MagicMock()
    request = SimpleNamespace(
        event=SimpleNamespace(
            cache=SimpleNamespace(get=lambda k: "abc", delete=cache_delete),
            orga_urls=SimpleNamespace(html_export_download="/download/"),
        )
    )
    qs_delete = MagicMock()
    filter_mock = MagicMock(return_value=SimpleNamespace(delete=qs_delete))
    monkeypatch.setattr(
        exports_views,
        "CachedFile",
        SimpleNamespace(objects=SimpleNamespace(filter=filter_mock)),
    )

    res = view.post(request, event="e")

    assert res.status_code == 302
    assert res["Location"] == "/download/"
    filter_mock.assert_called_once_with(id="abc")
    qs_delete.assert_called_once_with()
    cache_delete.assert_called_once_with("schedule_export_cached_file")


def test_v2_339_c2_branch_false_no_cached_file(monkeypatch):
    """Nhánh C2: L341→L344 (Sai) - cached_file_id falsy."""
    view = HtmlExportTriggerView()
    cache_delete = MagicMock()
    request = SimpleNamespace(
        event=SimpleNamespace(
            cache=SimpleNamespace(get=lambda k: None, delete=cache_delete),
            orga_urls=SimpleNamespace(html_export_download="/download/"),
        )
    )
    filter_mock = MagicMock()
    monkeypatch.setattr(
        exports_views,
        "CachedFile",
        SimpleNamespace(objects=SimpleNamespace(filter=filter_mock)),
    )

    res = view.post(request, event="e")

    assert res.status_code == 302
    assert res["Location"] == "/download/"
    filter_mock.assert_not_called()
    cache_delete.assert_not_called()
```
