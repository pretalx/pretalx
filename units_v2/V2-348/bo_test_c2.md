# V2-348 · `ReviewAssignment.form_invalid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 924–936)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_348_ReviewAssignment_form_invalid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-348-WB-01 | `START → 1 → 2 → EXIT` | L925→L926 (Đúng) |
| P2 | V2-348-WB-02 | `START → 1 → 3 → EXIT` | L925→L936 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-348-WB-01 | P1 | `test_c2_branch_L925_to_L926_htmx_true` | sentinel = object(); render_mock = MagicMock(return_value=sentinel); super_mock = MagicMock() (+5 thiết lập) | assert result is sentinel; render_mock.assert_called_once_with(view.request, 'orga/review/assignment.html#assignment-field', {'form_fiel…; super_mock.assert_not_called() | L925→L926 (Đúng) | Pass |
| V2-348-WB-02 | P2 | `test_c2_branch_L925_to_L936_htmx_false` | sentinel = object(); super_mock = MagicMock(return_value=sentinel); render_mock = MagicMock() (+5 thiết lập) | assert result is sentinel; super_mock.assert_called_once_with(form); render_mock.assert_not_called() | L925→L936 (Sai) | Pass |
