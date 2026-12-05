# U103 · `get_font_definitions` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/fonts.py` (dòng 23–60)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U103_get_font_definitions.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 26`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U103-WB-01 | `START → 2 → 3 → 2 → 18 → 3 → 4 → 3 → 5 → 6 → 2 → 6 → 7 → 8 → 7 → 9 → 10 → 9 → 11 → 12 → 11 → 13 → 14 → 15 → 14 → 16 → EXIT` | L33→L34 (lặp); L33→L60 (thoát vòng lặp); L34→L35 (Đúng); L34→L36 (Sai); L37→L33 (thoát vòng lặp); L37→L38 (lặp); L38→L39 (Đúng); L38→L40 (Sai); L45→L46 (Đúng); L45→L47 (Sai); L49→L50 (Đúng); L49→L52 (Sai); L53→L54 (Đúng); L53→L56 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U103-WB-01 | P1 | Kịch bản dựng trong test: handles variants formats and skips | assert 'font-family: "CustomSans";' in css; assert "url('/static/fonts/reg.woff2') format('woff2')" in css; assert "url('/static/fonts/reg.woff') format('woff')" in css; … (+5 assert) | L33→L34 (lặp); L33→L60 (thoát vòng lặp); L34→L35 (Đúng); L34→L36 (Sai); L37→L33 (thoát vòng lặp); L37→L38 (lặp); L38→L39 (Đúng); L38→L40 (Sai); L45→L46 (Đúng); L45→L47 (Sai); L49→L50 (Đúng); L49→L52 (Sai); L53→L54 (Đúng); L53→L56 (Sai) | Pass |
