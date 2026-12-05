# U362 · `SubmitterAccessCodeTable.value_submission_types` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 83–86)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U362_SubmitterAccessCodeTable_value_submission_types.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U362-WB-01 | `START → 1 → EXIT` | for submission_type in record.submission_types.al… = lặp; for submission_type in record.submission_types.al… = thoát |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U362-WB-01 | P1 | submission_types=[namespace(name='Talk'), namespace(name='Workshop')] | expected=['Talk', 'Workshop'] ¦ assert table.value_submission_types(record) == expected | for submission_type in record.submission_types.al… = lặp; for submission_type in record.submission_types.al… = thoát | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
