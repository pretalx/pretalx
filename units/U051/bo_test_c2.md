# U051 · `get_font_css` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/fonts.py` (dòng 63–101)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U051_get_font_css.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 26`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U051-WB-01 | `START → 1 → 3 → 5 → 6 → 5 → 7 → 8 → 9 → 11 → 12 → 13 → 14 → 13 → 15 → 16 → EXIT` | L72→L75 (Sai); L76→L79 (Sai); L80→L81 (Đúng); L80→L82 (Sai); L82→L83 (Đúng); L85→L88 (Sai); L90→L91 (Đúng); L95→L96 (Đúng); L95→L97 (Sai); L97→L98 (Đúng) |
| P2 | U051-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 9 → 11 → 13 → 14 → 15 → 17 → EXIT` | L72→L75 (Sai); L76→L79 (Sai); L80→L81 (Đúng); L82→L85 (Sai); L85→L88 (Sai); L90→L93 (Sai); L95→L96 (Đúng); L97→L99 (Sai) |
| P3 | U051-WB-03 | `START → 1 → 3 → 4 → 3 → 5 → 7 → 9 → 10 → EXIT` | L72→L75 (Sai); L76→L77 (Đúng); L76→L79 (Sai); L80→L82 (Sai); L82→L85 (Sai); L85→L86 (Đúng) |
| P4 | U051-WB-04 | `START → 1 → 2 → EXIT` | L72→L73 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U051-WB-01 | P1 | Kịch bản dựng trong test: text and both fonts with font face | assert "@font-face" in text_only_css; assert '--font-family: "BodyFont", var(--font-fallback);' in text_only_css; assert "--font-family-title:" not in text_only_css; … (+2 assert) | L72→L75 (Sai); L76→L79 (Sai); L80→L81 (Đúng); L80→L82 (Sai); L82→L83 (Đúng); L85→L88 (Sai); L90→L91 (Đúng); L95→L96 (Đúng); L95→L97 (Sai); L97→L98 (Đúng) | Pass |
| U051-WB-02 | P2 | Kịch bản dựng trong test: heading only without font face | assert "@font-face" not in css; assert '--font-family-title: "HeadFont", var(--font-fallback);' in css; assert "--font-family:" not in css | L72→L75 (Sai); L76→L79 (Sai); L80→L81 (Đúng); L82→L85 (Sai); L85→L88 (Sai); L90→L93 (Sai); L95→L96 (Đúng); L97→L99 (Sai) | Pass |
| U051-WB-03 | P3 | Kịch bản dựng trong test: returns empty when no registered or matching fonts | assert fonts_module.get_font_css(event) == "" | L72→L75 (Sai); L76→L77 (Đúng); L76→L79 (Sai); L80→L82 (Sai); L82→L85 (Sai); L85→L86 (Đúng) | Pass |
| U051-WB-04 | P4 | Kịch bản dựng trong test: returns empty when no fonts configured | assert fonts_module.get_font_css(event) == ""; assert called == [] | L72→L73 (Đúng) | Pass |
