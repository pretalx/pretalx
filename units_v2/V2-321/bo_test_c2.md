# V2-321 · `TestMailView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 69–106)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_321_TestMailView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 7`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-321-WB-01 | `START → 1 → 3 → EXIT` | L70→L80 (Sai) |
| P2 | V2-321-WB-02 | `START → 1 → 2 → EXIT` | L70→L71 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-321-WB-01 | P1 | `test_test_mail_view_post_logs_error_when_send_fails[exc0]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_321_TestMailView_post.py` | L70→L80 (Sai) | Pass |
| V2-321-WB-02 | P2 | `test_test_mail_view_post_without_admins_shows_error` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_321_TestMailView_post.py` | L70→L71 (Đúng) | Pass |
