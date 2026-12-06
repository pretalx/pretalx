# V2-026 · `BulkTagging.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 409–450)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_026_BulkTagging_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 25`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-026-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 7 → 11 → 8 → 9 → 11 → 12 → 13 → 16 → 17 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L430 (Đúng); L435→L436 (Đúng); L436→L437 (Đúng); L448→L449 (Đúng) |
| P2 | V2-026-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 7 → 11 → 8 → 10 → 11 → 12 → 14 → 16 → 18 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L432 (Sai); L435→L436 (Đúng); L436→L441 (Sai); L448→L450 (Sai) |
| P3 | V2-026-WB-03 | `START → 1 → 2 → EXIT` | L410→L411 (Đúng) |
| P4 | V2-026-WB-04 | `START → 1 → 3 → 4 → 5 → EXIT` | L410→L414 (Sai); L422→L423 (Đúng) |
| P5 | V2-026-WB-05 | `START → 1 → 3 → 4 → 6 → 7 → 11 → 15 → 16 → 18 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L435 (thoát vòng lặp); L435→L447 (Sai); L448→L450 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-026-WB-01 | P1 | `test_bulk_tagging_post_applies_tags_and_redirects_or_renders[add]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_026_BulkTagging_post.py` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L430 (Đúng); L435→L436 (Đúng); L436→L437 (Đúng); L448→L449 (Đúng) | Pass |
| V2-026-WB-02 | P2 | `test_bulk_tagging_post_applies_tags_and_redirects_or_renders[remove]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_026_BulkTagging_post.py` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L432 (Sai); L435→L436 (Đúng); L436→L441 (Sai); L448→L450 (Sai) | Pass |
| V2-026-WB-03 | P3 | `test_bulk_tagging_post_invalid_form` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_026_BulkTagging_post.py` | L410→L411 (Đúng) | Pass |
| V2-026-WB-04 | P4 | `test_bulk_tagging_post_no_submissions_selected` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_026_BulkTagging_post.py` | L410→L414 (Sai); L422→L423 (Đúng) | Pass |
| V2-026-WB-05 | P5 | `test_bulk_tagging_post_zero_matching_submissions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_026_BulkTagging_post.py` | L410→L414 (Sai); L422→L426 (Sai); L428→L435 (thoát vòng lặp); L435→L447 (Sai); L448→L450 (Sai) | Pass |
