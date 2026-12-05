# U185 · `LogMixin.delete` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 181–192)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U185_LogMixin_delete.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U185-WB-01 | `START → 1 → 2 → EXIT` | L184→L190 (Đúng) |
| P2 | U185-WB-02 | `START → 1 → 3 → EXIT` | L184→L192 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U185-WB-01 | P1 | Kịch bản dựng trong test: logs on parent when enabled | assert result == "deleted"; assert obj.delete_calls == [(("arg1",), {"using": "default"})]; assert parent_calls == [("talk.resource.delete", {"person": "bob"})] | L184→L190 (Đúng) | Pass |
| U185-WB-02 | P2 | skip_log=False; log_prefix=None; log_parent=namespace(log_action=<function <lambda> at 0x00000229EABB8FE0>) | assert obj.delete(skip_log=skip_log) == "deleted" | L184→L192 (Sai) | Pass |
