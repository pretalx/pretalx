# V2-065 · `update_token_events` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/domain/auth_token.py` (dòng 10–33)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_065_update_token_events.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B7', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-065-WB-01 | `START → 1 → 3 → 7 → 8 → 10 → 11 → 12 → EXIT` | L14→L18 (Sai); L18→L26 (Sai); L28→L30 (Sai); L31→L32 (Đúng) |
| P2 | V2-065-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L14→L18 (Sai); L18→L22 (Đúng); L22→L23 (Đúng) |
| P3 | V2-065-WB-03 | `START → 1 → 2 → EXIT` | L14→L17 (Đúng) |
| P4 | V2-065-WB-04 | `START → 1 → 3 → 4 → 6 → EXIT` | L14→L18 (Sai); L18→L22 (Đúng); L22→L25 (Sai) |
| P5 | V2-065-WB-05 | `START → 1 → 3 → 7 → 8 → 9 → EXIT` | L14→L18 (Sai); L18→L26 (Sai); L28→L29 (Đúng) |
| P6 | V2-065-WB-06 | `START → 1 → 3 → 7 → 8 → 10 → 11 → EXIT` | L14→L18 (Sai); L18→L26 (Sai); L28→L30 (Sai); L31→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-065-WB-01 | P1 | `test_c2_limited_events_removed_and_empty_expires` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_065_update_token_events.py` | L14→L18 (Sai); L18→L26 (Sai); L28→L30 (Sai); L31→L32 (Đúng) | Pass |
| V2-065-WB-02 | P2 | `test_c2_all_events_empty_permitted_expires` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_065_update_token_events.py` | L14→L18 (Sai); L18→L22 (Đúng); L22→L23 (Đúng) | Pass |
| V2-065-WB-03 | P3 | `test_c2_admin_returns_early` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_065_update_token_events.py` | L14→L17 (Đúng) | Pass |
| V2-065-WB-04 | P4 | `test_c2_all_events_non_empty_permitted_no_expire` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_065_update_token_events.py` | L14→L18 (Sai); L18→L22 (Đúng); L22→L25 (Sai) | Pass |
| V2-065-WB-05 | P5 | `test_c2_limited_events_no_removal_returns_early` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_065_update_token_events.py` | L14→L18 (Sai); L18→L26 (Sai); L28→L29 (Đúng) | Pass |
| V2-065-WB-06 | P6 | `test_c2_limited_events_removed_and_still_exists` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_065_update_token_events.py` | L14→L18 (Sai); L18→L26 (Sai); L28→L30 (Sai); L31→thoát hàm (Sai) | Pass |
