# U095 · `_scan_markdown_state` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/preview.py` (dòng 27–41)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U095_scan_markdown_state.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 23`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U095-WB-01 | `START → 1 → 2 → 1 → 14 → 2 → 4 → 7 → 8 → 7 → 10 → 8 → 1 → 8 → 9 → 10 → 12 → 1 → 12 → 13 → EXIT` | L28→L29 (lặp); L28→L41 (thoát vòng lặp); L29→L31 (Sai); L31→L34 (Sai); L34→L35 (Đúng); L34→L37 (Sai); L35→L28 (Sai); L35→L36 (Đúng); L37→L39 (Sai); L39→L28 (Sai); L39→L40 (Đúng) |
| P2 | U095-WB-02 | `START → 1 → 2 → 1 → 14 → 2 → 3 → 2 → 4 → 5 → 4 → 7 → 5 → 1 → 7 → 10 → 11 → 10 → 12 → 1 → EXIT` | L28→L29 (lặp); L28→L41 (thoát vòng lặp); L29→L30 (Đúng); L29→L31 (Sai); L31→L32 (Đúng); L31→L34 (Sai); L32→L28 (Sai); L34→L37 (Sai); L37→L38 (Đúng); L37→L39 (Sai); L39→L28 (Sai) |
| P3 | U095-WB-03 | `START → 1 → 2 → 1 → 14 → 2 → 4 → 5 → 4 → 7 → 5 → 1 → 5 → 6 → 7 → 10 → 11 → EXIT` | L28→L29 (lặp); L28→L41 (thoát vòng lặp); L29→L31 (Sai); L31→L32 (Đúng); L31→L34 (Sai); L32→L28 (Sai); L32→L33 (Đúng); L34→L37 (Sai); L37→L38 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U095-WB-01 | P1 | text='[label](https://example.com)'; initial_state=0 | expected_state=0 ¦ assert _scan_markdown_state(text, initial_state) == expected_state | L28→L29 (lặp); L28→L41 (thoát vòng lặp); L29→L31 (Sai); L31→L34 (Sai); L34→L35 (Đúng); L34→L37 (Sai); L35→L28 (Sai); L35→L36 (Đúng); L37→L39 (Sai); L39→L28 (Sai); L39→L40 (Đúng) | Pass |
| U095-WB-02 | P2 | text='`code\nnext line'; initial_state=0 | expected_state=0 ¦ assert _scan_markdown_state(text, initial_state) == expected_state | L28→L29 (lặp); L28→L41 (thoát vòng lặp); L29→L30 (Đúng); L29→L31 (Sai); L31→L32 (Đúng); L31→L34 (Sai); L32→L28 (Sai); L34→L37 (Sai); L37→L38 (Đúng); L37→L39 (Sai); L39→L28 (Sai) | Pass |
| U095-WB-03 | P3 | text='`code`'; initial_state=0 | expected_state=0 ¦ assert _scan_markdown_state(text, initial_state) == expected_state | L28→L29 (lặp); L28→L41 (thoát vòng lặp); L29→L31 (Sai); L31→L32 (Đúng); L31→L34 (Sai); L32→L28 (Sai); L32→L33 (Đúng); L34→L37 (Sai); L37→L38 (Đúng) | Pass |
