# U336 · `TableFilter.field` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 125–126)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U336_TableFilter_field.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U336-WB-01 | `START → 1 → EXIT` | self._field = Sai |
| P2 | U336-WB-02 | `START → 1 → EXIT` | self._field = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U336-WB-01 | P1 | field='' | expected='status' ¦ assert table_filter.field == expected | self._field = Sai | Pass |
| U336-WB-02 | P2 | field='custom_field' | expected='custom_field' ¦ assert table_filter.field == expected | self._field = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
