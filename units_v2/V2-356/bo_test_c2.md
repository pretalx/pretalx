# V2-356 · `SubmissionSignup.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 969–975)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_356_SubmissionSignup_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-356-WB-01 | `START → 1 → 2 → EXIT` | L971→L972 (Đúng) |
| P2 | V2-356-WB-02 | `START → 1 → 3 → EXIT` | L971→L975 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-356-WB-01 | P1 | `test_V2_356_c2_form_valid` | msg_mock = MagicMock(); redirect_mock = MagicMock(return_value='redirected'); form = MagicMock() (+4 thiết lập) | assert result == 'redirected'; form.save.assert_called_once_with(); msg_mock.assert_called_once_with(req, phrases.base.saved) (+2 assert) | L971→L972 (Đúng) | Pass |
| V2-356-WB-02 | P2 | `test_V2_356_c2_form_invalid` | msg_mock = MagicMock(); form = MagicMock(); form.is_valid.return_value = False (+3 thiết lập) | assert result == 'get_response'; form.save.assert_not_called(); msg_mock.assert_not_called() (+1 assert) | L971→L975 (Sai) | Pass |
