# U211 · `apply_date_edit` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/domain/event.py` (dòng 361–391)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U211_apply_date_edit.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U211-WB-01 | `START → 1 → 3 → 5 → EXIT` | L367→L369 (Sai); L375→L383 (Sai); L383→thoát hàm (Sai) |
| P2 | U211-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L367→L369 (Sai); L375→L377 (Đúng); L383→L385 (Đúng) |
| P3 | U211-WB-03 | `START → 1 → 2 → EXIT` | L367→L368 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U211-WB-01 | P1 | Kịch bản dựng trong test: extends without moving or deleting | assert moved == []; assert talks_qs.update_calls == [] | L367→L369 (Sai); L375→L383 (Sai); L383→thoát hàm (Sai) | Pass |
| U211-WB-02 | P2 | Kịch bản dựng trong test: moves slots and deschedules when shortened | assert moved == [(event, dt.timedelta(days=1))]; assert talks_qs.update_calls == [{"start": None, "end": None, "room": None}]; assert avail_qs.deleted is True | L367→L369 (Sai); L375→L377 (Đúng); L383→L385 (Đúng) | Pass |
| U211-WB-03 | P3 | Kịch bản dựng trong test: returns early when no scheduled talks | assert event_domain.apply_date_edit(event, old_event) is None | L367→L368 (Đúng) | Pass |
