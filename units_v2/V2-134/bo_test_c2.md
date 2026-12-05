# V2-134 · `TeamSerializer.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/team.py` (dòng 78–99)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_134_TeamSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-134-WB-01 | `START → 1 → 3 → EXIT` | L81→L91 (Sai); L91→thoát hàm (Sai) |
| P2 | V2-134-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L81→L82 (Đúng); L91→L96 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-134-WB-01 | P1 | `test_V2_134_C2_both_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_134_TeamSerializer___init.py` | L81→L91 (Sai); L91→thoát hàm (Sai) | Pass |
| V2-134-WB-02 | P2 | `test_V2_134_C2_both_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_134_TeamSerializer___init.py` | L81→L82 (Đúng); L91→L96 (Đúng) | Pass |
