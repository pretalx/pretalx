# U333 · `QuestionColumn.apply_custom_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 497–507)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U333_QuestionColumn_apply_custom_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U333-WB-01 | `START → 1 → EXIT` | is_descending = Sai |
| P2 | U333-WB-02 | `START → 1 → EXIT` | is_descending = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U333-WB-01 | P1 | is_descending=False | assert result_qs is qs; assert "_question_42_answer" in qs.annotations; assert order_keys == [expected_key] | is_descending = Sai | Pass |
| U333-WB-02 | P2 | is_descending=True | assert result_qs is qs; assert "_question_42_answer" in qs.annotations; assert order_keys == [expected_key] | is_descending = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
