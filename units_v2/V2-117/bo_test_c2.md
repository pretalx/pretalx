# U166 · `ReviewAssignmentForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 36–70)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U166_ReviewAssignmentForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U166-WB-01 | `START → 2 → 3 → 2 → 7 → 3 → 4 → 3 → 6 → 4 → 2 → 4 → 5 → EXIT` | L62→L65 (lặp); L62→L70 (thoát vòng lặp); L65→L66 (Đúng); L65→L69 (Sai); L66→L62 (thoát vòng lặp); L66→L67 (lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U166-WB-01 | P1 | Kịch bản dựng trong test: review assignment form init uses event defaults and groups teams | assert form.review_mapping == {}; assert form.reviewers.ordered_by == "name"; assert form.submissions.ordered_by == "title"; … (+2 assert) | L62→L65 (lặp); L62→L70 (thoát vòng lặp); L65→L66 (Đúng); L65→L69 (Sai); L66→L62 (thoát vòng lặp); L66→L67 (lặp) | Pass |
