# U302 · `get_full_notifications` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/notifications.py` (dòng 37–48)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U302_get_full_notifications.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U302-WB-01 | `START → 1 → 3 → EXIT` | L41→L43 (Sai) |
| P2 | U302-WB-02 | `START → 1 → 2 → EXIT` | L41→L42 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U302-WB-01 | P1 | Kịch bản dựng trong test: filters scheduled talks for speaker | assert result == {"create": filtered_talks, "update": []}; assert calls == [{"submission__speakers": speaker}] | L41→L43 (Sai) | Pass |
| U302-WB-02 | P2 | current_schedule=None; speaker=namespace(pk=1) | assert get_full_notifications(speaker, event) == {"create": [], "update": []} | L41→L42 (Đúng) | Pass |
