# U206 · `StaleTolerantGenericForeignKeyDescriptor.__get__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/fields.py` (dòng 44–54)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U206_StaleTolerantGenericForeignKeyDescriptor___get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U206-WB-01 | `START → 1 → 3 → 5 → EXIT` | L45→L48 (Sai); L48→L54 (Sai) |
| P2 | U206-WB-02 | `START → 1 → 3 → 4 → EXIT` | L45→L48 (Sai); L48→L49 (Đúng) |
| P3 | U206-WB-03 | `START → 1 → 2 → EXIT` | L45→L46 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U206-WB-01 | P1 | Kịch bản dựng trong test: stale tolerant gfk get delegates directly for non raise fetch mode | assert descriptor.__get__(instance, SimpleNamespace) == "direct-object"; assert instance._state.fetch_mode is models.FETCH_ONE | L45→L48 (Sai); L48→L54 (Sai) | Pass |
| U206-WB-02 | P2 | Kịch bản dựng trong test: stale tolerant gfk get restores fetch raise on exception | assert instance._state.fetch_mode is models.FETCH_RAISE; ném RuntimeError | L45→L48 (Sai); L48→L49 (Đúng) | Pass |
| U206-WB-03 | P3 | Kịch bản dựng trong test: stale tolerant gfk get returns none when model is gone | assert result is None; assert cached == [(instance, None)] | L45→L46 (Đúng) | Pass |
