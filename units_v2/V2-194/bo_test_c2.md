# V2-194 · `SubmissionCard.draw` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/cards.py` (dòng 107–162)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_194_SubmissionCard_draw.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-194-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT ; START → 1 → 3 → EXIT` | L152→L153 (Đúng); L159→L160 (Đúng) |
| P2 | V2-194-WB-02 | `START → 1 → 3 → EXIT` | L152→L159 (Sai); L159→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-194-WB-01 | P1 | `test_submission_card_draw_renders_optional_sections[An abstract-Internal notes-speakers0-5]` | Tham số (abstract, notes, speakers, expected_paragraphs) = ('An abstract', 'Internal notes', [SimpleNamespace(get_display_name=lambda: 'Alice')], 5); submission = _make_submission(abstract=abstract, notes=notes, speaker… | assert card.text_location == 0; assert len(pdf_draws) == 1; assert len(rendered_paragraphs) == expected_paragraphs (+2 assert) | L152→L153 (Đúng); L159→L160 (Đúng) | Pass |
| V2-194-WB-02 | P2 | `test_submission_card_draw_renders_optional_sections[--speakers1-3]` | Tham số (abstract, notes, speakers, expected_paragraphs) = ('', '', [], 3); submission = _make_submission(abstract=abstract, notes=notes, speakers=speakers); styles = cards.get_style('Helvetica', 'Helvetica', 'Helvetica… | assert card.text_location == 0; assert len(pdf_draws) == 1; assert len(rendered_paragraphs) == expected_paragraphs (+2 assert) | L152→L159 (Sai); L159→thoát hàm (Sai) | Pass |
