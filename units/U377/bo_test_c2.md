# U377 · `BulkReview._build_row` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 300–308)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U377_BulkReview__build_row.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U377-WB-01 | `START → 1 → EXIT` | for category in self.categories = lặp; for category in self.categories = thoát |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U377-WB-01 | P1 | Kịch bản dựng trong test: bulk review build row | assert row == { "submission": submission, "form": form, "score_fields": ["field-c1", "field-c2"], "state": "saved", } | for category in self.categories = lặp; for category in self.categories = thoát | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
