# V2-012 · `talk_card` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 41–108)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_012_talk_card.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 28`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-012-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 6 → 8 → 9 → 10 → 11 → 13 → 14 → 15 → 19 → 20 → 19 → EXIT` | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L94 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P2 | V2-012-WB-02 | `START → 1 → 2 → 4 → 6 → 7 → 6 → 8 → 10 → 17 → 19 → 20 → 19 → EXIT` | L54→L55 (Đúng); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L107 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P3 | V2-012-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → 6 → 8 → 10 → 11 → 12 → 19 → 20 → 19 → EXIT` | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L84 (Đúng); L84→L85 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P4 | V2-012-WB-04 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 6 → 8 → 9 → 10 → 11 → 13 → 14 → 16 → 19 → 20 → 19 → EXIT` | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L96 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |
| P5 | V2-012-WB-05 | `START → 1 → 3 → 4 → 6 → 7 → 6 → 8 → 10 → 17 → 18 → 19 → 20 → 19 → EXIT` | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L102 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-012-WB-01 | P1 | `test_talk_card_adds_spacing_on_tall_card_with_speaker` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_012_talk_card.py` | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L94 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| V2-012-WB-02 | P2 | `test_talk_card_without_submission` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_012_talk_card.py` | L54→L55 (Đúng); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L107 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| V2-012-WB-03 | P3 | `test_talk_card_joins_speaker_and_locale_when_card_is_short` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_012_talk_card.py` | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L84 (Đúng); L84→L85 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| V2-012-WB-04 | P4 | `test_talk_card_truncates_title_and_speaker` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_012_talk_card.py` | L54→L62 (Sai); L74→L75 (Đúng); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L81 (Đúng); L83→L84 (Đúng); L84→L91 (Sai); L93→L96 (Sai); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
| V2-012-WB-05 | P5 | `test_talk_card_without_speaker_still_shows_locale` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_012_talk_card.py` | L54→L62 (Sai); L74→L77 (Sai); L77→L78 (lặp); L77→L80 (thoát vòng lặp); L80→L83 (Sai); L83→L101 (Sai); L101→L102 (Đúng); L107→L108 (lặp); L107→thoát hàm (thoát vòng lặp) | Pass |
