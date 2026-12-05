# U050 · `TalkSlotViewSet.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 312–379)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U050_TalkSlotViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 32`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U050-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 9 → 12 → 13 → 14 → 15 → 16 → 18 → 20 → 22 → EXIT` | L313→L316 (Sai); L316→L317 (Đúng); L326→L327 (Đúng); L328→L333 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L361 (Đúng); L365→L371 (Sai); L376→L379 (Sai) |
| P2 | U050-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 12 → 14 → 18 → 20 → 21 → EXIT` | L313→L316 (Sai); L316→L319 (Sai); L326→L327 (Đúng); L328→L329 (Đúng); L350→L356 (Sai); L356→L365 (Sai); L365→L371 (Sai); L376→L377 (Đúng) |
| P3 | U050-WB-03 | `START → 1 → 3 → 5 → 6 → 11 → 12 → 13 → 14 → 15 → 17 → 18 → 19 → EXIT` | L313→L316 (Sai); L316→L319 (Sai); L326→L342 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L363 (Sai); L365→L366 (Đúng) |
| P4 | U050-WB-04 | `START → 1 → 2 → EXIT` | L313→L314 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U050-WB-01 | P1 | Kịch bản dựng trong test: talk slot get queryset list orga expanded with active filter | assert result is query; assert query.filter_kwargs == {"schedule__event": view.event}; assert submission_query.select_related_calls == [ ("event", "submission_type", "track") ]; … (+2 assert) | L313→L316 (Sai); L316→L317 (Đúng); L326→L327 (Đúng); L328→L333 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L361 (Đúng); L365→L371 (Sai); L376→L379 (Sai) | Pass |
| U050-WB-02 | P2 | Kịch bản dựng trong test: talk slot get queryset list public unexpanded filters current schedule | assert result is query; assert submission_query.only_args == ("code", "duration", "submission_type", "event"); assert query.filter_kwargs == {"schedule": current_schedule} | L313→L316 (Sai); L316→L319 (Sai); L326→L327 (Đúng); L328→L329 (Đúng); L350→L356 (Sai); L356→L365 (Sai); L365→L371 (Sai); L376→L377 (Đúng) | Pass |
| U050-WB-03 | P3 | Kịch bản dựng trong test: talk slot get queryset retrieve expanded | assert result is query; assert ( "submission", "submission__event", "submission__submission_type", "submission__track", "schedule__event", ) in query.select_related_calls; assert ("submission__track",) in query.select_related_calls; … (+1 assert) | L313→L316 (Sai); L316→L319 (Sai); L326→L342 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L363 (Sai); L365→L366 (Đúng) | Pass |
| U050-WB-04 | P4 | Kịch bản dựng trong test: talk slot get queryset returns default without event | assert view.get_queryset() is sentinel_qs | L313→L314 (Đúng) | Pass |
