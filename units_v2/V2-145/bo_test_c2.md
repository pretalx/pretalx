# V2-145 · `JsonSubfieldMixin.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 82–94)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_145_JsonSubfieldMixin_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B4', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-145-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L83→L86 (Sai); L92→L94 (Sai) |
| P2 | V2-145-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L83→L84 (Đúng); L92→L93 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-145-WB-01 | P1 | `test_c2_super_save_false_and_commit_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_145_JsonSubfieldMixin_save.py` | L83→L86 (Sai); L92→L94 (Sai) | Pass |
| V2-145-WB-02 | P2 | `test_c2_super_save_true_and_commit_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_145_JsonSubfieldMixin_save.py` | L83→L84 (Đúng); L92→L93 (Đúng) | Pass |
