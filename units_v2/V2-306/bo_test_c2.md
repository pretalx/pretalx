# V2-306 · `WriteSessionMailForm.speaker_only_recipients` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 142–147)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-306-WB-01 | `START → 1 → 2 → EXIT` | L144→L145 (Đúng) |
| P2 | V2-306-WB-02 | `START → 1 → 2 → EXIT` | L144→L145 (Đúng) |
| P3 | V2-306-WB-03 | `START → 1 → 3 → EXIT` | L144→L146 (Sai) |
| P4 | V2-306-WB-04 | `START → 1 → 3 → EXIT` | L144→L146 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-306-WB-01 | P1 | `test_V2_306_C2_branch_L144_true_no_cleaned_data` | obj = SimpleNamespace(cleaned_data=None, has_filters=False) | assert _eval_prop(obj) is False | L144→L145 (Đúng) | Pass |
| V2-306-WB-02 | P2 | `test_V2_306_C2_branch_L144_true_no_speakers` | obj = SimpleNamespace(cleaned_data={'speakers': []}, has_filters=False) | assert _eval_prop(obj) is False | L144→L145 (Đúng) | Pass |
| V2-306-WB-03 | P3 | `test_V2_306_C2_branch_L144_false_returns_true` | obj = SimpleNamespace(cleaned_data={'speakers': ['s1'], 'submissions': []}, has_filters=F… | assert _eval_prop(obj) is True | L144→L146 (Sai) | Pass |
| V2-306-WB-04 | P4 | `test_V2_306_C2_branch_L144_false_returns_false_with_filters` | obj = SimpleNamespace(cleaned_data={'speakers': ['s1'], 'submissions': []}, has_filters=T… | assert _eval_prop(obj) is False | L144→L146 (Sai) | Pass |
