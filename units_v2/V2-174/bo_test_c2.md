# V2-174 · `SpeakerTable.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/speaker.py` (dòng 265–272)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_174_SpeakerTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-174-WB-01 | `START → 1 → 3 → 4 → EXIT` | L267→L269 (Sai); L271→thoát hàm (Sai) |
| P2 | V2-174-WB-02 | `START → 1 → 2 → 4 → 5 → EXIT` | L267→L268 (Đúng); L271→L272 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-174-WB-01 | P1 | `test_c2_branch_perm_given_and_has_update_perm` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_174_SpeakerTable___init.py` | L267→L269 (Sai); L271→thoát hàm (Sai) | Pass |
| V2-174-WB-02 | P2 | `test_c2_branch_perm_none_and_no_update_perm` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_174_SpeakerTable___init.py` | L267→L268 (Đúng); L271→L272 (Đúng) | Pass |
