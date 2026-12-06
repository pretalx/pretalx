# V2-254 · `LogMixin.delete` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 181–192)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_254_LogMixin_delete.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-254-WB-01 | `START → 1 → 2 → EXIT` | L184→L190 (Đúng) |
| P2 | V2-254-WB-02 | `START → 1 → 3 → EXIT` | L184→L192 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-254-WB-01 | P1 | `test_delete_logs_on_parent_when_enabled` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_254_LogMixin_delete.py` | L184→L190 (Đúng) | Pass |
| V2-254-WB-02 | P2 | `test_delete_skips_parent_logging_when_disabled_or_unconfigured[False-None-log_parent3]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_254_LogMixin_delete.py` | L184→L192 (Sai) | Pass |
