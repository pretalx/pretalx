# U155 · `ChoiceFilter._grouped_choices` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 311–321)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U155_ChoiceFilter__grouped_choices.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U155-WB-01 | `START → 2 → 3 → 2 → 8 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → EXIT` | L313→L314 (lặp); L313→L321 (thoát vòng lặp); L315→L316 (Đúng); L315→L317 (Sai); L317→L318 (Đúng); L317→L320 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U155-WB-01 | P1 | Kịch bản dựng trong test: choice filter grouped choices handles grouped and ungrouped entries | assert choice_filter._grouped_choices() == [ ("Group 1", [("a", "Alpha"), ("b", "Beta")]), ("c", "Gamma"), ("Group 2", [("d", "Delta")]), ] | L313→L314 (lặp); L313→L321 (thoát vòng lặp); L315→L316 (Đúng); L315→L317 (Sai); L317→L318 (Đúng); L317→L320 (Sai) | Pass |
