# V2-085 · `OutboxSend.single_send` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 164–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_085_OutboxSend_single_send.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = [{'from': 'B1', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B4', 'label': 'Sai'}, {'from': 'B10', 'to': 'B11', 'label': ''}, {'from': 'B11', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B11', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B8', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': 'lặp'}, {'from': 'B5', 'to': 'B7', 'label': 'thoát vòng lặp'}, {'from': 'B6', 'to': 'B5', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'B8', 'to': 'B10', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': 'Đúng'}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-085-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 7 → EXIT` | L175→L178 (Sai); L179→L180 (Đúng); L180→L181 (lặp); L180→L182 (thoát vòng lặp) |
| P2 | V2-085-WB-02 | `START → 1 → 3 → 4 → 8 → 9 → 11 → EXIT` | L175→L178 (Sai); L179→L183 (Sai); L184→L188 (Sai) |
| P3 | V2-085-WB-03 | `START → 1 → 3 → 4 → 8 → 9 → 10 → EXIT` | L175→L178 (Sai); L179→L183 (Sai); L184→L185 (Đúng) |
| P4 | V2-085-WB-04 | `START → 1 → 2 → EXIT` | L175→L176 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-085-WB-01 | P1 | `test_V2_085_C2_branch_errors_loop` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_085_OutboxSend_single_send.py` | L175→L178 (Sai); L179→L180 (Đúng); L180→L181 (lặp); L180→L182 (thoát vòng lặp) | Pass |
| V2-085-WB-02 | P2 | `test_V2_085_C2_branch_hx_request_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_085_OutboxSend_single_send.py` | L175→L178 (Sai); L179→L183 (Sai); L184→L188 (Sai) | Pass |
| V2-085-WB-03 | P3 | `test_V2_085_C2_branch_hx_request_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_085_OutboxSend_single_send.py` | L175→L178 (Sai); L179→L183 (Sai); L184→L185 (Đúng) | Pass |
| V2-085-WB-04 | P4 | `test_V2_085_C2_branch_not_draft` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_085_OutboxSend_single_send.py` | L175→L176 (Đúng) | Pass |
