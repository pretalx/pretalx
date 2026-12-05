# U065 · `EventDashboardView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 314–466)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U065_EventDashboardView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U065-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 11 → 13 → EXIT` | L332→L343 (Sai); L343→L354 (Sai); L354→L355 (Đúng); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) |
| P2 | U065-WB-02 | `START → 1 → 2 → 7 → 8 → 9 → 10 → 11 → 12 → EXIT` | L332→L333 (Đúng); L372→L373 (Đúng); L400→L401 (Đúng); L426→L427 (Đúng) |
| P3 | U065-WB-03 | `START → 1 → 3 → 4 → 7 → 9 → 11 → 13 → EXIT` | L332→L343 (Sai); L343→L344 (Đúng); L372→L400 (Sai); L400→L425 (Sai); L426→L436 (Sai) |
| P4 | U065-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 11 → 13 → EXIT` | L332→L343 (Sai); L343→L354 (Sai); L354→L358 (Sai); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U065-WB-01 | P1 | date_from=datetime.date(2025, 5, 10); date_to=datetime.date(2025, 5, 12) | expect_running=True ¦ assert ctx["running_day"] == 2; assert ctx["running_day_total"] == 3; assert "running_day" not in ctx | L332→L343 (Sai); L343→L354 (Sai); L354→L355 (Đúng); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| U065-WB-02 | P2 | Kịch bản dựng trong test: dashboard get context data before event with talks and speakers | assert ctx["activation_blockers"] == ["blocker-1"]; assert ctx["attention_items"] == ["att"]; assert any(t["large"] == 5 and t["priority"] == 10 for t in ctx["tiles"]); … (+1 assert) | L332→L333 (Đúng); L372→L373 (Đúng); L400→L401 (Đúng); L426→L427 (Đúng) | Pass |
| U065-WB-03 | P3 | Kịch bản dựng trong test: dashboard get context data after event no talks no submissions | assert ctx["activation_blockers"] == []; assert any(t["large"] == 3 and t["priority"] == 80 for t in ctx["tiles"]); assert any(t["large"] == 7 and t["priority"] == 60 for t in ctx["tiles"]) | L332→L343 (Sai); L343→L344 (Đúng); L372→L400 (Sai); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| U065-WB-04 | P4 | date_from=datetime.date(2025, 5, 11); date_to=datetime.date(2025, 5, 11) | expect_running=False ¦ assert ctx["running_day"] == 2; assert ctx["running_day_total"] == 3; assert "running_day" not in ctx | L332→L343 (Sai); L343→L354 (Sai); L354→L358 (Sai); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |
