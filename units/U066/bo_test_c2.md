# U066 · `create_submission` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 36–103)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U066_create_submission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 28`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U066-WB-01 | `START → 1 → 2 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 10 → 12 → 13 → 14 → 15 → 16 → 17 → EXIT` | L71→L72 (Đúng); L79→L81 (Sai); L81→L82 (Đúng); L83→L84 (Đúng); L88→L89 (Đúng); L93→L94 (lặp); L93→L95 (thoát vòng lặp); L96→L97 (Đúng); L98→L99 (Đúng); L101→L102 (Đúng) |
| P2 | U066-WB-02 | `START → 1 → 4 → 6 → 8 → 10 → 12 → 14 → 16 → 18 → EXIT` | L71→L81 (Sai); L81→L83 (Sai); L83→L87 (Sai); L88→L93 (Sai); L93→L95 (thoát vòng lặp); L96→L98 (Sai); L98→L100 (Sai); L101→L103 (Sai) |
| P3 | U066-WB-03 | `START → 1 → 2 → 3 → EXIT` | L71→L72 (Đúng); L79→L80 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U066-WB-01 | P1 | Kịch bản dựng trong test: full side effects | assert result is sub; assert saves == [{}]; assert tags_set == [["t1"]]; … (+6 assert) | L71→L72 (Đúng); L79→L81 (Sai); L81→L82 (Đúng); L83→L84 (Đúng); L88→L89 (Đúng); L93→L94 (lặp); L93→L95 (thoát vòng lặp); L96→L97 (Đúng); L98→L99 (Đúng); L101→L102 (Đúng) | Pass |
| U066-WB-02 | P2 | Kịch bản dựng trong test: draft minimal path | assert saves == []; assert tags_set == []; assert processed == []; … (+1 assert) | L71→L81 (Sai); L81→L83 (Sai); L83→L87 (Sai); L88→L93 (Sai); L93→L95 (thoát vòng lặp); L96→L98 (Sai); L98→L100 (Sai); L101→L103 (Sai) | Pass |
| U066-WB-03 | P3 | Kịch bản dựng trong test: raises on before signal veto | ném SubmissionError | L71→L72 (Đúng); L79→L80 (Đúng) | Pass |
