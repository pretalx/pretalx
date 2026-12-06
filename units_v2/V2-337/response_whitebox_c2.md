# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-337` (`TableExportView.export_table_class`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/views/exports.py` (dòng 74–77)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_337_TableExportView_export_table_class.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-337-WB-01 | `START → 1 → 2 → EXIT` | L75→L76 (Đúng) |
| P2 | V2-337-WB-02 | `START → 1 → 3 → EXIT` | L75→L77 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-337-WB-01 | P1 | `test_v2_337_c2_branch_true_object_exists` | tbl = object(); view = TableExportView(); view.object = SimpleNamespace(table_class=tbl) (+1 thiết lập) | assert view.export_table_class is tbl; get_table_mock.assert_not_called() | L75→L76 (Đúng) | Pass |
| V2-337-WB-02 | P2 | `test_v2_337_c2_branch_false_object_none` | tbl = object(); ev = SimpleNamespace(); view = TableExportView() (+3 thiết lập) | assert view.export_table_class is tbl; get_table_mock.assert_called_once_with(ev, 'speakers') | L75→L77 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_337_TableExportView_export_table_class.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_337_TableExportView_export_table_class.py
# V2-337 (TableExportView.export_table_class) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import exports as exports_views
from pretalx.orga.views.exports import TableExportView

pytestmark = pytest.mark.unit


def test_v2_337_c2_branch_true_object_exists(monkeypatch):
    """Nhánh C2: L75→L76 (Đúng) - self.object truthy."""
    tbl = object()
    view = TableExportView()
    view.object = SimpleNamespace(table_class=tbl)
    get_table_mock = MagicMock()
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is tbl
    get_table_mock.assert_not_called()


def test_v2_337_c2_branch_false_object_none(monkeypatch):
    """Nhánh C2: L75→L77 (Sai) - self.object falsy."""
    tbl = object()
    ev = SimpleNamespace()
    view = TableExportView()
    view.object = None
    view.request = SimpleNamespace(event=ev, GET={"table": "speakers"})
    get_table_mock = MagicMock(return_value=tbl)
    monkeypatch.setattr(exports_views, "get_exportable_table", get_table_mock)

    assert view.export_table_class is tbl
    get_table_mock.assert_called_once_with(ev, "speakers")
```
