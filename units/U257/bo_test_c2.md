# U257 · `version_prefix` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/widget.py` (dòng 65–71)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U257_version_prefix.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U257-WB-01 | `START → 1 → 2 → EXIT` | L69→L70 (Đúng) |
| P2 | U257-WB-02 | `START → 1 → 3 → EXIT` | L69→L71 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U257-WB-01 | P1 | version=''; current_schedule=namespace(version='2.0') | expected='2.0' ¦ assert result == expected | L69→L70 (Đúng) | Pass |
| U257-WB-02 | P2 | version='1.5'; current_schedule=namespace(version='2.0') | expected='1.5' ¦ assert result == expected | L69→L71 (Sai) | Pass |
