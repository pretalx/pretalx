# V2-365 · `UserForm.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 421–432)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_365_UserForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-365-WB-01 | `START → 1 → 2 → EXIT` | L423→L424 (Đúng) |
| P2 | V2-365-WB-02 | `START → 1 → 3 → EXIT` | L423→L426 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-365-WB-01 | P1 | `test_V2_365_C2_branch_L423_true_returns_existing_user_id` | mock_create = MagicMock(); form = SimpleNamespace(cleaned_data={'user_id': 10}) | assert UserForm.save(form) == 10; mock_create.assert_not_called() | L423→L424 (Đúng) | Pass |
| V2-365-WB-02 | P2 | `test_V2_365_C2_branch_L423_false_creates_and_stores_user_id` | mock_create = MagicMock(return_value=SimpleNamespace(pk=55)); form = SimpleNamespace(cleaned_data={'register_email': 'new@example.com', 'register_name'… | assert UserForm.save(form) == 55; assert form.cleaned_data['user_id'] == 55; mock_create.assert_called_once_with(email='new@example.com', name='New User', password='password123') | L423→L426 (Sai) | Pass |
