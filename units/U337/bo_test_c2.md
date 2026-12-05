# U337 · `TableFilter.template_name` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 133–135)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U337_TableFilter_template_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U337-WB-01 | `START → 1 → EXIT` | self.control == RANGE = Sai |
| P2 | U337-WB-02 | `START → 1 → EXIT` | self.control == RANGE = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U337-WB-01 | P1 | control='multi' | expected='common/tables/controls/widget.html' ¦ assert table_filter.template_name == expected | self.control == RANGE = Sai | Pass |
| U337-WB-02 | P2 | control='range' | expected='common/tables/controls/range.html' ¦ assert table_filter.template_name == expected | self.control == RANGE = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
