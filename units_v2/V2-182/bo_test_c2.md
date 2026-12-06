# V2-182 · `ReviewSubmission.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 693–706)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_182_ReviewSubmission_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-182-WB-01 | `START → 1 → 3 → 5 → EXIT` | L695→L700 (Sai); L700→L706 (Sai) |
| P2 | V2-182-WB-02 | `START → 1 → 2 → EXIT` | L695→L696 (Đúng) |
| P3 | V2-182-WB-03 | `START → 1 → 3 → 4 → EXIT` | L695→L700 (Sai); L700→L701 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-182-WB-01 | P1 | `test_review_submission_post_delegates_to_super` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_182_ReviewSubmission_post.py` | L695→L700 (Sai); L700→L706 (Sai) | Pass |
| V2-182-WB-02 | P2 | `test_review_submission_post_abstain` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_182_ReviewSubmission_post.py` | L695→L696 (Đúng) | Pass |
| V2-182-WB-03 | P3 | `test_review_submission_post_skip_for_now` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_182_ReviewSubmission_post.py` | L695→L700 (Sai); L700→L701 (Đúng) | Pass |
