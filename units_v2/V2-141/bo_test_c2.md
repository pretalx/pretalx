# V2-141 · `ProfileStep.set_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 427–438)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_141_ProfileStep_set_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 6`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-141-WB-01 | `START → 1 → 2 → 3 → EXIT` | L433→L434 (Đúng); L435→thoát hàm (Sai) |
| P2 | V2-141-WB-02 | `START → 1 → EXIT` | L433→thoát hàm (Sai) |
| P3 | V2-141-WB-03 | `START → 1 → 2 → 3 → 4 → EXIT` | L433→L434 (Đúng); L435→L436 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-141-WB-01 | P1 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj2-None]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_141_ProfileStep_set_data.py` | L433→L434 (Đúng); L435→thoát hàm (Sai) | Pass |
| V2-141-WB-02 | P2 | `test_profile_step_set_data_persists_non_keep_avatar_action[None-None]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_141_ProfileStep_set_data.py` | L433→thoát hàm (Sai) | Pass |
| V2-141-WB-03 | P3 | `test_profile_step_set_data_persists_non_keep_avatar_action[request_obj4-upload]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_141_ProfileStep_set_data.py` | L433→L434 (Đúng); L435→L436 (Đúng) | Pass |
