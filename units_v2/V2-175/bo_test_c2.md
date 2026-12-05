# V2-175 · `QuestionView.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 464–473)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_175_QuestionView_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'lặp'}, {'from': 'B4', 'to': 'B6', 'label': 'thoát vòng lặp'}, {'from': 'B5', 'to': 'B4', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-175-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 6 → EXIT` | L466→L468 (Sai); L469→L470 (lặp); L469→L473 (thoát vòng lặp) |
| P2 | V2-175-WB-02 | `START → 1 → 2 → EXIT` | L466→L467 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-175-WB-01 | P1 | `test_V2_175_C2_02_single_item_loop_enter_and_exit` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_175_QuestionView_post.py` | L466→L468 (Sai); L469→L470 (lặp); L469→L473 (thoát vòng lặp) | Pass |
| V2-175-WB-02 | P2 | `test_V2_175_C2_01_missing_order_true_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_175_QuestionView_post.py` | L466→L467 (Đúng) | Pass |
