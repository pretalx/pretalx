# U136 · `QuestionColumnMixin._load_all_answers` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 77–105)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U136_QuestionColumnMixin__load_all_answers.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U136-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → EXIT` | L86→L90 (Sai); L103→L104 (lặp); L103→thoát hàm (thoát vòng lặp) |
| P2 | U136-WB-02 | `START → 1 → 2 → EXIT` | L86→L87 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U136-WB-01 | P1 | Kịch bản dựng trong test: question column mixin load all answers populates and handles zero answers | assert table._answers_cache == {}; assert captured_filters[-1]["submission_id__in"] == [1, 2]; assert captured_filters[-1]["question__in"] == [q1]; … (+1 assert) | L86→L90 (Sai); L103→L104 (lặp); L103→thoát hàm (thoát vòng lặp) | Pass |
| U136-WB-02 | P2 | Kịch bản dựng trong test: question column mixin load all answers empty records | assert table._answers_cache == {} | L86→L87 (Đúng) | Pass |
