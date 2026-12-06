# V2-323 · `AdminUserVerificationView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 234–245)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_323_AdminUserVerificationView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-323-WB-01 | `START → 1 → 2 → 4 → EXIT` | L237→L241 (Đúng) |
| P2 | V2-323-WB-02 | `START → 1 → 3 → 4 → EXIT` | L237→L244 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-323-WB-01 | P1 | `test_v2_323_c2_branch_true_valid_state` | user = SimpleNamespace(code='U1'); set_state = MagicMock(); msg_success = MagicMock() (+3 thiết lập) | assert AdminUserVerificationView.post(SimpleNamespace(), request, code='U1') == 'REDIRECT'; set_state.assert_called_once_with(user, EmailVerificationState.VERIFIED, actor=actor); msg_success.assert_called_once_with(requ… | L237→L241 (Đúng) | Pass |
| V2-323-WB-02 | P2 | `test_v2_323_c2_branch_false_invalid_state` | user = SimpleNamespace(code='U1'); set_state = MagicMock(); msg_success = MagicMock() (+2 thiết lập) | assert AdminUserVerificationView.post(SimpleNamespace(), request, code='U1') == 'REDIRECT'; set_state.assert_not_called(); msg_success.assert_not_called() (+1 assert) | L237→L244 (Sai) | Pass |
