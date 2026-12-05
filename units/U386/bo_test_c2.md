# U386 · `active_schedule_pks` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/room.py` (dòng 35–39)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U386_active_schedule_pks.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U386-WB-01 | `START → 1 → 2 → EXIT` | L37→L38 (Đúng) |
| P2 | U386-WB-02 | `START → 1 → 3 → EXIT` | L37→L39 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U386-WB-01 | P1 | Kịch bản dựng trong test: with current schedule | assert active_schedule_pks(event) == [10, 20] | L37→L38 (Đúng) | Pass |
| U386-WB-02 | P2 | Kịch bản dựng trong test: without current schedule | assert active_schedule_pks(event) == [10] | L37→L39 (Sai) | Pass |
