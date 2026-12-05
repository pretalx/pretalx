# V2-047 · `EventAuth.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/auth.py` (dòng 145–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_047_EventAuth_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B10', 'label': 'Sai'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B5', 'label': 'khớp'}, {'from': 'B4', 'to': 'B6', 'label': 'không khớp'}, {'from': 'B5', 'to': 'B10', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'khớp'}, {'from': 'B6', 'to': 'B8', 'label': 'không khớp'}, {'from': 'B7', 'to': 'B10', 'label': ''}, {'from': 'B8', 'to': 'B10', 'label': 'không khớp'}, {'from': 'B8', 'to': 'B9', 'label': 'khớp'}, {'from': 'B9', 'to': 'B10', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-047-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 8 → 10 → 12 → EXIT` | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L179 (không khớp); L179→L181 (không khớp) |
| P2 | V2-047-WB-02 | `START → 1 → 2 → EXIT` | L168→L169 (Đúng) |
| P3 | V2-047-WB-03 | `START → 1 → 3 → 4 → 12 → EXIT` | L168→L171 (Sai); L173→L181 (Sai) |
| P4 | V2-047-WB-04 | `START → 1 → 3 → 4 → 5 → 6 → 7 → EXIT` | L168→L171 (Sai); L173→L174 (Đúng); L175→L176 (khớp) |
| P5 | V2-047-WB-05 | `START → 1 → 3 → 4 → 5 → 6 → 8 → 9 → EXIT` | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L178 (khớp) |
| P6 | V2-047-WB-06 | `START → 1 → 3 → 4 → 5 → 6 → 8 → 10 → 11 → EXIT` | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L179 (không khớp); L179→L180 (khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-047-WB-01 | P1 | `test_c2_target_match_cases[unknown-/base/]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_047_EventAuth_post.py` | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L179 (không khớp); L179→L181 (không khớp) | Pass |
| V2-047-WB-02 | P2 | `test_c2_missing_child_session_raises` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_047_EventAuth_post.py` | L168→L169 (Đúng) | Pass |
| V2-047-WB-03 | P3 | `test_c2_no_target_redirects_base` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_047_EventAuth_post.py` | L168→L171 (Sai); L173→L181 (Sai) | Pass |
| V2-047-WB-04 | P4 | `test_c2_target_match_cases[cfp-/cfp/]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_047_EventAuth_post.py` | L168→L171 (Sai); L173→L174 (Đúng); L175→L176 (khớp) | Pass |
| V2-047-WB-05 | P5 | `test_c2_target_match_cases[schedule-/sched/]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_047_EventAuth_post.py` | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L178 (khớp) | Pass |
| V2-047-WB-06 | P6 | `test_c2_target_match_cases[wip_schedule-/wip/]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_047_EventAuth_post.py` | L168→L171 (Sai); L173→L174 (Đúng); L175→L177 (không khớp); L177→L179 (không khớp); L179→L180 (khớp) | Pass |
