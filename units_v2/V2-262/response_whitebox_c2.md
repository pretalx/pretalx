# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-262` (`TableFilterSet.is_set`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/common/tables/filters.py` (dòng 540–545)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_262_TableFilterSet_is_set.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-262-WB-01 | `START → 1 → 3 → EXIT` | L542→L544 (Sai) |
| P2 | V2-262-WB-02 | `START → 1 → 2 → EXIT` | L542→L543 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-262-WB-01 | P1 | `test_V2_262_c2_existing_filter_all_boolean_outcomes` | f_set = SimpleNamespace(has_value=lambda v: v is not None, is_default=lambda v: v == 'def…; fs = SimpleNamespace(filters={'a': f_set, 'b': f_set, 'c': f_set}, values={'a': 'custom',… | assert TableFilterSet.is_set(fs, 'a') is True; assert TableFilterSet.is_set(fs, 'b') is False; assert TableFilterSet.is_set(fs, 'c') is False | L542→L544 (Sai) | Pass |
| V2-262-WB-02 | P2 | `test_V2_262_c2_missing_filter` | fs = SimpleNamespace(filters={}, values={}) | assert TableFilterSet.is_set(fs, 'missing') is False | L542→L543 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_262_TableFilterSet_is_set.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_262_TableFilterSet_is_set.py
# V2-262 (TableFilterSet.is_set) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from pretalx.common.tables.filters import TableFilterSet


pytestmark = pytest.mark.unit


def test_V2_262_c2_missing_filter():
    fs = SimpleNamespace(filters={}, values={})
    assert TableFilterSet.is_set(fs, "missing") is False


def test_V2_262_c2_existing_filter_all_boolean_outcomes():
    f_set = SimpleNamespace(
        has_value=lambda v: v is not None,
        is_default=lambda v: v == "default",
    )
    fs = SimpleNamespace(
        filters={"a": f_set, "b": f_set, "c": f_set},
        values={"a": "custom", "b": "default", "c": None},
    )
    assert TableFilterSet.is_set(fs, "a") is True
    assert TableFilterSet.is_set(fs, "b") is False
    assert TableFilterSet.is_set(fs, "c") is False
```
