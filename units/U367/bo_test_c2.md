# U367 · `ReviewTable._raw_score` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 506–507)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U367_ReviewTable__raw_score.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U367-WB-01 | `START → 1 → EXIT` | value is None = Sai |
| P2 | U367-WB-02 | `START → 1 → EXIT` | value is None = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U367-WB-01 | P1 | value=4.26 | expected=Decimal('4.3') ¦ assert table._raw_score(value) == expected | value is None = Sai | Pass |
| U367-WB-02 | P2 | value=None | expected=None ¦ assert table._raw_score(value) == expected | value is None = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
