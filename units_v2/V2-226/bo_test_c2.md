# U182 · `RequestRequire.get_help_text` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/forms.py` (dòng 161–181)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U182_RequestRequire_get_help_text.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U182-WB-01 | `START → 1 → 3 → EXIT` | L162→L164 (Sai) |
| P2 | U182-WB-02 | `START → 1 → 2 → EXIT` | L162→L163 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U182-WB-01 | P1 | text=''; min_length=5; max_length=10; count_in='chars' | expected='Please write between 5 and 10 characters.' ¦ assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected | L162→L164 (Sai) | Pass |
| U182-WB-02 | P2 | text='Base'; min_length=None; max_length=None; count_in='chars' | expected='Base' ¦ assert RequestRequire.get_help_text(text, min_length, max_length, count_in) == expected | L162→L163 (Đúng) | Pass |
