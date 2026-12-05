# V2-214 · `RoomOrgaSerializer.update` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/room.py` (dòng 51–58)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_214_RoomOrgaSerializer_update.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-214-WB-01 | `START → 1 → 3 → EXIT` | L54→L58 (Sai) |
| P2 | V2-214-WB-02 | `START → 1 → 2 → EXIT` | L54→L55 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-214-WB-01 | P1 | `test_V2_214_C2_branch_L54_false_availabilities_is_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_214_RoomOrgaSerializer_update.py` | L54→L58 (Sai) | Pass |
| V2-214-WB-02 | P2 | `test_V2_214_C2_branch_L54_true_availabilities_not_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_214_RoomOrgaSerializer_update.py` | L54→L55 (Đúng) | Pass |
