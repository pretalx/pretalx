# U255 · `SubmissionCard.draw` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/cards.py` (dòng 107–162)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U255_SubmissionCard_draw.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U255-WB-01 | `START → 1 → 3 → EXIT` | L152→L159 (Sai); L159→thoát hàm (Sai) |
| P2 | U255-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L152→L153 (Đúng); L159→L160 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U255-WB-01 | P1 | abstract=''; notes=''; speakers=[] | expected_paragraphs=3 ¦ assert card.text_location == 0; assert len(pdf_draws) == 1; assert len(rendered_paragraphs) == expected_paragraphs; … (+2 assert) | L152→L159 (Sai); L159→thoát hàm (Sai) | Pass |
| U255-WB-02 | P2 | abstract='An abstract'; notes='Internal notes'; speakers=[namespace(get_display_name=<function <lambda> at 0x00000229EAE43880>)] | expected_paragraphs=5 ¦ assert card.text_location == 0; assert len(pdf_draws) == 1; assert len(rendered_paragraphs) == expected_paragraphs; … (+2 assert) | L152→L153 (Đúng); L159→L160 (Đúng) | Pass |
