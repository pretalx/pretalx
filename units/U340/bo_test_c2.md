# U340 · `title_segment` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/page_title.py` (dòng 10–13)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U340_title_segment.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U340-WB-01 | `START → 1 → EXIT` | value = Sai |
| P2 | U340-WB-02 | `START → 1 → EXIT` | value = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U340-WB-01 | P1 | value='   ' | expected='' ¦ assert title_segment(value) == expected | value = Sai | Pass |
| U340-WB-02 | P2 | value='  Schedule ::  ' | expected='Schedule :: ' ¦ assert title_segment(value) == expected | value = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
