# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-320` (`TableExportTable.count_filters`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/orga/tables/table_export.py` (dòng 76–84)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_320_TableExportTable_count_filters.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-320-WB-01 | `START → 1 → 2 → EXIT` | L77→L78 (Đúng) |
| P2 | V2-320-WB-02 | `START → 1 → 3 → EXIT` | L77→L79 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-320-WB-01 | P1 | `test_v2_320_c2_branch_true_empty_filters` | get_defaults = MagicMock(); table = SimpleNamespace(get_filter_defaults=get_defaults); record = SimpleNamespace(filters={}, table_class=object) | assert TableExportTable.count_filters(table, record) == 0; get_defaults.assert_not_called() | L77→L78 (Đúng) | Pass |
| V2-320-WB-02 | P2 | `test_v2_320_c2_branch_false_counts_non_default_filters` | get_defaults = MagicMock(return_value={'a': ['1'], 'b': ['2']}); table = SimpleNamespace(get_filter_defaults=get_defaults); record = SimpleNamespace(filters={'a': '1', 'b': '99', 'c': '3'}, table_class='MyTable') | assert TableExportTable.count_filters(table, record) == 2; get_defaults.assert_called_once_with('MyTable') | L77→L79 (Sai) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_320_TableExportTable_count_filters.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_320_TableExportTable_count_filters.py
from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.orga.tables import table_export as table_export_module
from pretalx.orga.tables.table_export import TableExportTable


def test_v2_320_c2_branch_true_empty_filters():
    """Phủ nhánh L77->L78 (True): record.filters rỗng."""
    get_defaults = MagicMock()
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={}, table_class=object)

    assert TableExportTable.count_filters(table, record) == 0
    get_defaults.assert_not_called()


def test_v2_320_c2_branch_false_counts_non_default_filters(monkeypatch):
    """Phủ nhánh L77->L79 (False) và cả 2 kết quả so sánh trong generator comprehension."""
    monkeypatch.setattr(table_export_module, "_as_values", lambda v: [str(v)])
    get_defaults = MagicMock(return_value={"a": ["1"], "b": ["2"]})
    table = SimpleNamespace(get_filter_defaults=get_defaults)
    record = SimpleNamespace(filters={"a": "1", "b": "99", "c": "3"}, table_class="MyTable")

    assert TableExportTable.count_filters(table, record) == 2
    get_defaults.assert_called_once_with("MyTable")
```
