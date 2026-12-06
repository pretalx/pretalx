# V2-322 · `AdminUserView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 196–215)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_322_AdminUserView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-322-WB-01 | `START → 1 → 3 → EXIT` | L198→L215 (Sai) |
| P2 | V2-322-WB-02 | `START → 1 → 2 → 3 → EXIT` | L198→L199 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-322-WB-01 | P1 | `test_v2_322_c2_branch_false_non_detail` | parent_cls = AdminUserView.__mro__[1]; pending_mock = MagicMock(); view = AdminUserView.__new__(AdminUserView) (+2 thiết lập) | assert result == {'parent': 1}; pending_mock.assert_not_called() | L198→L215 (Sai) | Pass |
| V2-322-WB-02 | P2 | `test_v2_322_c2_branch_true_detail` | parent_cls = AdminUserView.__mro__[1]; filtered_qs = MagicMock(); filtered_qs.select_related.return_value = ['s1'] (+11 thiết lập) | assert result['parent'] == 1; assert result['pending_email_expired'] is False; assert result['teams'] == ['t1'] (+4 assert) | L198→L199 (Đúng) | Pass |
