# U058 · `apply_uploaded_options` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/question.py` (dòng 42–90)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U058_apply_uploaded_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 31`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U058-WB-01 | `START → 2 → 4 → 9 → 10 → 13 → 14 → 13 → 18 → 14 → 15 → 14 → 16 → 13 → 16 → 17 → 18 → 19 → 20 → 21 → 20 → 22 → EXIT` | L45→L48 (Sai); L48→L56 (Sai); L58→L59 (Đúng); L68→L69 (lặp); L68→L78 (thoát vòng lặp); L70→L71 (Đúng); L70→L73 (Sai); L74→L68 (Sai); L74→L75 (Đúng); L79→L80 (Đúng); L83→L84 (lặp); L83→L89 (thoát vòng lặp) |
| P2 | U058-WB-02 | `START → 2 → 4 → 5 → 6 → 7 → 6 → 8 → EXIT` | L45→L48 (Sai); L48→L49 (Đúng); L52→L53 (lặp); L52→L54 (thoát vòng lặp) |
| P3 | U058-WB-03 | `START → 2 → 4 → 9 → 11 → 13 → 14 → 13 → 18 → 14 → 16 → 13 → 18 → 22 → EXIT` | L45→L48 (Sai); L48→L56 (Sai); L58→L62 (Sai); L68→L69 (lặp); L68→L78 (thoát vòng lặp); L70→L73 (Sai); L74→L68 (Sai); L79→L89 (Sai) |
| P4 | U058-WB-04 | `START → 2 → 3 → EXIT` | L45→L46 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U058-WB-01 | P1 | Kịch bản dựng trong test: merges multilingual i18n options | assert existing_same.position == 1; assert existing_moved.position == 2; assert len(created) == 1; … (+3 assert) | L45→L48 (Sai); L48→L56 (Sai); L58→L59 (Đúng); L68→L69 (lặp); L68→L78 (thoát vòng lặp); L70→L71 (Đúng); L70→L73 (Sai); L74→L68 (Sai); L74→L75 (Đúng); L79→L80 (Đúng); L83→L84 (lặp); L83→L89 (thoát vòng lặp) | Pass |
| U058-WB-02 | P2 | Kịch bản dựng trong test: replaces answers and options | assert deleted == ["answers", "options"]; assert created == [ {"answer": "Alpha", "position": 1}, {"answer": "Beta", "position": 2}, ] | L45→L48 (Sai); L48→L49 (Đúng); L52→L53 (lặp); L52→L54 (thoát vòng lặp) | Pass |
| U058-WB-03 | P3 | Kịch bản dựng trong test: monolingual with only existing options in place | assert created == []; assert updated == [([], ["position"])] | L45→L48 (Sai); L48→L56 (Sai); L58→L62 (Sai); L68→L69 (lặp); L68→L78 (thoát vòng lặp); L70→L73 (Sai); L74→L68 (Sai); L79→L89 (Sai) | Pass |
| U058-WB-04 | P4 | Kịch bản dựng trong test: returns early for empty options | assert question_domain.apply_uploaded_options( question=question, options=[], replace=False ) is None | L45→L46 (Đúng) | Pass |
