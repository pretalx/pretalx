# V2-113 · `Organiser.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/models/organiser.py` (dòng 72–83)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_113_Organiser_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-113-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → EXIT` | L74→L76 (Sai); L78→L79 (Đúng); L80→L81 (Đúng) |
| P2 | V2-113-WB-02 | `START → 1 → 3 → 4 → 6 → EXIT` | L74→L76 (Sai); L78→L80 (Sai); L80→thoát hàm (Sai) |
| P3 | V2-113-WB-03 | `START → 1 → 2 → EXIT` | L74→L75 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-113-WB-01 | P1 | `test_c2_adding_false_and_exists_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_113_Organiser_clean.py` | L74→L76 (Sai); L78→L79 (Đúng); L80→L81 (Đúng) | Pass |
| V2-113-WB-02 | P2 | `test_c2_adding_true_and_exists_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_113_Organiser_clean.py` | L74→L76 (Sai); L78→L80 (Sai); L80→thoát hàm (Sai) | Pass |
| V2-113-WB-03 | P3 | `test_c2_empty_slug_returns_early` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_113_Organiser_clean.py` | L74→L75 (Đúng) | Pass |
