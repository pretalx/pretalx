# V2-059 · `render_diff` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/text/diff.py` (dòng 88–155)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_059_render_diff.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-059-WB-01 | `START → 1 → 2 → 1 → 6 → 3 → 5 → 7 → 8 → 7 → 14 → 9 → 10 → 9 → 11 → 12 → EXIT` | L111→L112 (Đúng); L111→L122 (Sai); L113→L115 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp) |
| P2 | V2-059-WB-02 | `START → 1 → 6 → 7 → 8 → 7 → 14 → 9 → 10 → 9 → 11 → 12 → 11 → 13 → EXIT` | L111→L122 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp); L137→L140 (không khớp) |
| P3 | V2-059-WB-03 | `START → 1 → 2 → 3 → 4 → EXIT` | L111→L112 (Đúng); L113→L114 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-059-WB-01 | P1 | `test_change_row_localized_dict_diffs` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_059_render_diff.py` | L111→L112 (Đúng); L111→L122 (Sai); L113→L115 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp) | Pass |
| V2-059-WB-02 | P2 | `test_render_diff_markdown_diff_invokes_render_markdown` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_059_render_diff.py` | L111→L122 (Sai); L131→L132 (lặp); L131→L145 (thoát vòng lặp); L134→L135 (khớp); L134→L137 (không khớp); L137→L138 (khớp); L137→L140 (không khớp) | Pass |
| V2-059-WB-03 | P3 | `test_render_diff_non_diff_without_markdown` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_059_render_diff.py` | L111→L112 (Đúng); L113→L114 (Đúng) | Pass |
