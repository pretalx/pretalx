# U147 · `get_option_count_help_text` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/validators/question.py` (dòng 11–28)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U147_get_option_count_help_text.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U147-WB-01 | `START → 1 → 3 → 4 → 5 → EXIT` | L12→L14 (Sai); L15→L16 (Đúng); L16→L17 (Đúng) |
| P2 | U147-WB-02 | `START → 1 → 3 → 7 → 8 → EXIT` | L12→L14 (Sai); L15→L24 (Sai); L24→L25 (Đúng) |
| P3 | U147-WB-03 | `START → 1 → 3 → 7 → 9 → EXIT` | L12→L14 (Sai); L15→L24 (Sai); L24→L27 (Sai) |
| P4 | U147-WB-04 | `START → 1 → 2 → EXIT` | L12→L13 (Đúng) |
| P5 | U147-WB-05 | `START → 1 → 3 → 4 → 6 → EXIT` | L12→L14 (Sai); L15→L16 (Đúng); L16→L21 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U147-WB-01 | P1 | text=''; min_number=2; max_number=2 | expected='Please select exactly 2 options.' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L16 (Đúng); L16→L17 (Đúng) | Pass |
| U147-WB-02 | P2 | text=''; min_number=2; max_number=None | expected='Please select at least 2 options.' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L24 (Sai); L24→L25 (Đúng) | Pass |
| U147-WB-03 | P3 | text=''; min_number=None; max_number=4 | expected='Please select at most 4 options.' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L24 (Sai); L24→L27 (Sai) | Pass |
| U147-WB-04 | P4 | text='Base help'; min_number=0; max_number=0 | expected='Base help' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L13 (Đúng) | Pass |
| U147-WB-05 | P5 | text='Base help'; min_number=1; max_number=3 | expected='Base help Please select between 1 and 3 options.' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L16 (Đúng); L16→L21 (Sai) | Pass |
