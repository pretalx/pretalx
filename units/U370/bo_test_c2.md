# U370 · `QuestionView.target_tables` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 250–251)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U370_QuestionView_target_tables.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U370-WB-01 | `START → 1 → EXIT` | for slug in self.list_target_slugs = lặp; for slug in self.list_target_slugs = thoát |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U370-WB-01 | P1 | Kịch bản dựng trong test: question view target tables | assert view.target_tables == { "submission": "table-submission", "speaker": "table-speaker", } | for slug in self.list_target_slugs = lặp; for slug in self.list_target_slugs = thoát | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
