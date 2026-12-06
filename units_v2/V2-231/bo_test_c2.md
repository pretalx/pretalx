# V2-231 · `SubmissionsEditView.signup_capacity` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 515–518)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_231_SubmissionsEditView_signup_capacity.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-231-WB-01 | `START → 1 → 3 → EXIT` | L516→L518 (Sai) |
| P2 | V2-231-WB-02 | `START → 1 → 2 → EXIT` | L516→L517 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-231-WB-01 | P1 | `test_V2_231_C2_branch_L516_false_signup_enabled` | view = SubmissionsEditView(); view.__dict__['signup_enabled'] = True; view.object = SimpleNamespace(effective_signup_capacity=42) | assert view.signup_capacity == 42 | L516→L518 (Sai) | Pass |
| V2-231-WB-02 | P2 | `test_V2_231_C2_branch_L516_true_signup_disabled` | view = SubmissionsEditView(); view.__dict__['signup_enabled'] = False | assert view.signup_capacity is None | L516→L517 (Đúng) | Pass |
