# U088 · `Command.build_cfp_stage` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 168–229)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U088_Command_build_cfp_stage.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 8`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U088-WB-01 | `START → 2 → 3 → 2 → 4 → EXIT` | L207→L208 (Đúng); L207→L214 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U088-WB-01 | P1 | Kịch bản dựng trong test: creates submissions and adds extra speakers | assert len(created_submissions) == 53; assert len(added_speakers) == 5; assert all( sub.submission_time >= fixed_now - timedelta(days=20) for sub in created_submissions ) | L207→L208 (Đúng); L207→L214 (Sai) | Pass |
