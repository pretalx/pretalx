# V2-261 · `BooleanFilter.selected_values` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 395–398)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_261_BooleanFilter_selected_values.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` | P1: `None` → `[EMPTY_VALUE]`; P2: `True` (hoặc truthy khác `None`) → `["true"]`; P3: `False` (hoặc falsy khác `None`) → `["false"]` | không có | `bool`/`None` – không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-261-BB-01 | `value`: P1 | `fake = SimpleNamespace()` | `BooleanFilter.selected_values(fake, None)` | `[EMPTY_VALUE]` (`["__none__"]`) | Đúng như kết quả mong đợi | Pass |
| V2-261-BB-02 | `value`: P2 | `fake = SimpleNamespace()` | `BooleanFilter.selected_values(fake, True)` | `["true"]` | Đúng như kết quả mong đợi | Pass |
| V2-261-BB-03 | `value`: P3 | `fake = SimpleNamespace()` | `BooleanFilter.selected_values(fake, False)` | `["false"]` | Đúng như kết quả mong đợi | Pass |
| V2-261-BB-04 | `value`: P3 (falsy khác `None`) | `fake = SimpleNamespace()` | `BooleanFilter.selected_values(fake, 0)` | `["false"]` | Đúng như kết quả mong đợi | Pass |
