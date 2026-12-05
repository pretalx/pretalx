# U221 · `ReviewForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 328–345)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U221_ReviewForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 13`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U221-WB-01 | `START → 2 → 3 → 2 → 7 → 3 → 4 → 3 → 5 → 2 → 5 → 6 → EXIT` | L332→L333 (lặp); L332→L340 (thoát vòng lặp); L335→L336 (Đúng); L335→L337 (Sai); L337→L332 (Sai); L337→L338 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U221-WB-01 | P1 | Kịch bản dựng trong test: review form clean collects scores and normalizes dash | assert captured == {"event": "event", "selected": ["5"]}; assert result["score_2"] == ""; assert form.errors == {} | L332→L333 (lặp); L332→L340 (thoát vòng lặp); L335→L336 (Đúng); L335→L337 (Sai); L337→L332 (Sai); L337→L338 (Đúng) | Pass |
