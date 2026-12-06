# V2-343 · `TeamView.form_handler` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 150–153)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_343_TeamView_form_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-343-WB-01 | `START → 1 → 2 → EXIT` | L151→L152 (Đúng) |
| P2 | V2-343-WB-02 | `START → 1 → 3 → EXIT` | L151→L153 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-343-WB-01 | P1 | `test_c2_branch_L151_to_L152_true` | sentinel = object(); super_mock = MagicMock(); view = TeamView() (+4 thiết lập) | assert result is sentinel; view.invite_form_handler.assert_called_once_with(req); super_mock.assert_not_called() | L151→L152 (Đúng) | Pass |
| V2-343-WB-02 | P2 | `test_c2_branch_L151_to_L153_false` | sentinel = object(); super_mock = MagicMock(return_value=sentinel); view = TeamView() (+4 thiết lập) | assert result is sentinel; super_mock.assert_called_once_with(req, 10, extra=True); view.invite_form_handler.assert_not_called() | L151→L153 (Sai) | Pass |
