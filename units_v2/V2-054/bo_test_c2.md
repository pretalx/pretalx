# V2-054 · `SessionMiddleware.process_response` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/domains.py` (dòng 29–69)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_054_SessionMiddleware_process_response.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 19`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-054-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → EXIT` | L39→L42 (Sai); L42→L43 (Đúng); L44→L45 (Đúng); L47→L48 (Đúng); L53→L54 (Đúng) |
| P2 | V2-054-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 9 → 11 → EXIT` | L39→L42 (Sai); L42→L44 (Sai); L44→L45 (Đúng); L47→L53 (Sai); L53→L69 (Sai) |
| P3 | V2-054-WB-03 | `START → 1 → 3 → 4 → 5 → 11 → EXIT` | L39→L42 (Sai); L42→L43 (Đúng); L44→L69 (Sai) |
| P4 | V2-054-WB-04 | `START → 1 → 2 → EXIT` | L39→L40 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-054-WB-01 | P1 | `test_process_response_saves_and_sets_cookie_with_expiry_and_update_error` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_054_SessionMiddleware_process_response.py` | L39→L42 (Sai); L42→L43 (Đúng); L44→L45 (Đúng); L47→L48 (Đúng); L53→L54 (Đúng) | Pass |
| V2-054-WB-02 | P2 | `test_process_response_skips_save_on_500_status` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_054_SessionMiddleware_process_response.py` | L39→L42 (Sai); L42→L44 (Sai); L44→L45 (Đúng); L47→L53 (Sai); L53→L69 (Sai) | Pass |
| V2-054-WB-03 | P3 | `test_process_response_accessed_not_modified_patches_vary_only` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_054_SessionMiddleware_process_response.py` | L39→L42 (Sai); L42→L43 (Đúng); L44→L69 (Sai) | Pass |
| V2-054-WB-04 | P4 | `test_process_response_deletes_cookie_when_session_empty_and_cookie_present` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_054_SessionMiddleware_process_response.py` | L39→L40 (Đúng) | Pass |
