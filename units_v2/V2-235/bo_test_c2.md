# V2-235 · `check_postgres_version_deploy` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/checks.py` (dòng 219–222)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_235_check_postgres_version_deploy.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-235-WB-01 | `START → 1 → 2 → EXIT` | L220→L221 (Đúng) |
| P2 | V2-235-WB-02 | `START → 1 → 3 → EXIT` | L220→L222 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-235-WB-01 | P1 | `test_V2_235_C2_branch_L220_true_app_configs_truthy` | called = [] | assert checks.check_postgres_version_deploy([object()]) == []; assert called == [] | L220→L221 (Đúng) | Pass |
| V2-235-WB-02 | P2 | `test_V2_235_C2_branch_L220_false_app_configs_falsy` | expected = ['W007'] | assert checks.check_postgres_version_deploy(None, databases=['default']) is expected | L220→L222 (Sai) | Pass |
