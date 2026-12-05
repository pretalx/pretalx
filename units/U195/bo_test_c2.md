# U195 · `QuestionsForm.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 361–389)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U195_QuestionsForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U195-WB-01 | `START → 2 → 3 → 2 → EXIT → 3 → 5 → EXIT` | L376→L377 (lặp); L376→thoát hàm (thoát vòng lặp); L379→L384 (Sai) |
| P2 | U195-WB-02 | `START → 2 → 3 → 4 → EXIT` | L376→L377 (lặp); L379→L380 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U195-WB-01 | P1 | Kịch bản dựng trong test: questions form save uses default and override targets | assert saved_calls == [ (1, "v1", "old-1", "override-sub"), (2, "v2", None, "default-spk"), (3, "v3", None, "default-rev"), ]; assert form.fields["q1"].answer == "saved-1"; assert form.fields["q2"].answer == "saved-2" | L376→L377 (lặp); L376→thoát hàm (thoát vòng lặp); L379→L384 (Sai) | Pass |
| U195-WB-02 | P2 | Kịch bản dựng trong test: questions form save raises when target missing | ném ValueError | L376→L377 (lặp); L379→L380 (Đúng) | Pass |
