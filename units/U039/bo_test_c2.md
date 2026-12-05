# U039 · `talk_card` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 41–108)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U039_talk_card.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 28`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U039-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 7 → 8 → 9 → 10 → 12 → 13 → 17 → 18 → 17 → EXIT` | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L94 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P2 | U039-WB-02 | `START → 1 → 2 → 3 → 5 → 6 → 5 → 7 → 9 → 15 → 17 → 18 → 17 → EXIT` | L54→L55 (Đúng); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L107 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P3 | U039-WB-03 | `START → 1 → 3 → 5 → 6 → 5 → 7 → 9 → 10 → 11 → 17 → 18 → 17 → EXIT` | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L84 (Đúng); L84→L85 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P4 | U039-WB-04 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 7 → 8 → 9 → 10 → 12 → 14 → 17 → 18 → 17 → EXIT` | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L96 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P5 | U039-WB-05 | `START → 1 → 3 → 5 → 6 → 5 → 7 → 9 → 15 → 16 → 17 → 18 → 17 → EXIT` | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L102 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U039-WB-01 | P1 | Kịch bản dựng trong test: adds spacing on tall card with speaker | assert lines.count(" " * 12) >= 2; assert any("Speaker" in line for line in lines) | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L94 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| U039-WB-02 | P2 | Kịch bản dựng trong test: without submission | assert any("Coffee" in line for line in lines); assert " " * 12 in lines | L54→L55 (Đúng); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L107 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| U039-WB-03 | P3 | Kịch bản dựng trong test: joins speaker and locale when card is short | assert any("Ale\u2026" in line for line in lines); assert any("en" in line for line in lines) | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L84 (Đúng); L84→L85 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| U039-WB-04 | P4 | Kịch bản dựng trong test: truncates title and speaker | assert any("…" in line for line in lines); assert any("en" in line for line in lines); assert lines[0] == " " * 12 | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L96 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| U039-WB-05 | P5 | Kịch bản dựng trong test: without speaker still shows locale | assert any("en" in line for line in lines) | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L102 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
