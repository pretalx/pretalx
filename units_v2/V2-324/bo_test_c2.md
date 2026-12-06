# V2-324 · `VerifyView.get_success_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 83–87)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_324_VerifyView_get_success_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-324-WB-01 | `START → 1 → 3 → EXIT` | L85→L87 (Sai) |
| P2 | V2-324-WB-02 | `START → 1 → 2 → EXIT` | L85→L86 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-324-WB-01 | P1 | `test_verify_view_get_success_url_builds_login_redirect_for_other_user` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_324_VerifyView_get_success_url.py` | L85→L87 (Sai) | Pass |
| V2-324-WB-02 | P2 | `test_verify_view_get_success_url_falls_back_to_event_list_for_same_user` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_324_VerifyView_get_success_url.py` | L85→L86 (Đúng) | Pass |
