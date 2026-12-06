# V2-194 · `SubmissionCard.draw` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/cards.py` (dòng 107–162)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_194_SubmissionCard_draw.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-194-WB-01 | `START → 1 → 3 → EXIT` | L152→L159 (Sai); L159→thoát hàm (Sai) |
| P2 | V2-194-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L152→L153 (Đúng); L159→L160 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-194-WB-01 | P1 | `test_submission_card_draw_renders_optional_sections[--speakers1-3]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_194_SubmissionCard_draw.py` | L152→L159 (Sai); L159→thoát hàm (Sai) | Pass |
| V2-194-WB-02 | P2 | `test_submission_card_draw_renders_optional_sections[An abstract-Internal notes-speakers0-5]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_194_SubmissionCard_draw.py` | L152→L153 (Đúng); L159→L160 (Đúng) | Pass |
