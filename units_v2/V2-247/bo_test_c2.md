# V2-247 · `Command.build_cfp_stage` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 168–229)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_247_Command_build_cfp_stage.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 8`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-247-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L207→L208 (Đúng); L207→L214 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-247-WB-01 | P1 | `test_build_cfp_stage_creates_submissions_and_adds_extra_speakers` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_247_Command_build_cfp_stage.py` | L207→L208 (Đúng); L207→L214 (Sai) | Pass |
