# U338 · `BooleanFilter.get_pills` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 403–404)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U338_BooleanFilter_get_pills.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U338-WB-01 | `START → 1 → EXIT` | value = Sai |
| P2 | U338-WB-02 | `START → 1 → EXIT` | value = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U338-WB-01 | P1 | value=False | expected_value='false'; expected_label='Featured: No' ¦ assert len(pills) == 1; assert pills[0].param == "featured"; assert pills[0].value == expected_value; … (+1 assert) | value = Sai | Pass |
| U338-WB-02 | P2 | value=True | expected_value='true'; expected_label='Featured: Yes' ¦ assert len(pills) == 1; assert pills[0].param == "featured"; assert pills[0].value == expected_value; … (+1 assert) | value = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
