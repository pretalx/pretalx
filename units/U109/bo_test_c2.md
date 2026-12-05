# U109 · `_resolve_fonts` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/cards.py` (dòng 165–201)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U109_resolve_fonts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 20`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U109-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → EXIT` | L176→L179 (Sai); L183→L184 (Đúng); L187→L188 (Đúng); L189→L190 (Đúng); L192→L193 (Đúng); L194→L195 (Đúng); L196→L197 (Đúng) |
| P2 | U109-WB-02 | `START → 1 → 3 → 4 → 5 → 7 → 8 → 9 → 11 → EXIT` | L176→L179 (Sai); L183→L184 (Đúng); L187→L188 (Đúng); L189→L192 (Sai); L192→L193 (Đúng); L194→L195 (Đúng); L196→L199 (Sai) |
| P3 | U109-WB-03 | `START → 1 → 3 → 4 → 7 → 8 → 12 → EXIT` | L176→L179 (Sai); L183→L184 (Đúng); L187→L192 (Sai); L192→L193 (Đúng); L194→L201 (Sai) |
| P4 | U109-WB-04 | `START → 1 → 3 → 7 → 12 → EXIT` | L176→L179 (Sai); L183→L192 (Sai); L192→L201 (Sai) |
| P5 | U109-WB-05 | `START → 1 → 2 → EXIT` | L176→L177 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U109-WB-01 | P1 | variants_by_font={'Head': {'bold', 'regular'}, 'Body': {'italic', 'regular'}} | expected=('Head-Bold', 'Body', 'Body-Italic') ¦ assert cards._resolve_fonts(event) == expected | L176→L179 (Sai); L183→L184 (Đúng); L187→L188 (Đúng); L189→L190 (Đúng); L192→L193 (Đúng); L194→L195 (Đúng); L196→L197 (Đúng) | Pass |
| U109-WB-02 | P2 | variants_by_font={'Head': {'regular'}, 'Body': {'regular'}} | expected=('Head', 'Body', 'Body') ¦ assert cards._resolve_fonts(event) == expected | L176→L179 (Sai); L183→L184 (Đúng); L187→L188 (Đúng); L189→L192 (Sai); L192→L193 (Đúng); L194→L195 (Đúng); L196→L199 (Sai) | Pass |
| U109-WB-03 | P3 | Kịch bản dựng trong test: when plugin fonts lack regular variant | assert cards._resolve_fonts(event) == ("Titillium-Bold", "Muli", "Muli-Italic") | L176→L179 (Sai); L183→L184 (Đúng); L187→L192 (Sai); L192→L193 (Đúng); L194→L201 (Sai) | Pass |
| U109-WB-04 | P4 | Kịch bản dựng trong test: without matching settings returns defaults | assert cards._resolve_fonts(event) == ("Titillium-Bold", "Muli", "Muli-Italic") | L176→L179 (Sai); L183→L192 (Sai); L192→L201 (Sai) | Pass |
| U109-WB-05 | P5 | Kịch bản dựng trong test: without event returns defaults | assert cards._resolve_fonts(None) == ("Titillium-Bold", "Muli", "Muli-Italic") | L176→L177 (Đúng) | Pass |
