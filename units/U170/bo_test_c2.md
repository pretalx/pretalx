# U170 · `EventLive.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/event.py` (dòng 229–253)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U170_EventLive_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U170-WB-01 | `START → 1 → 2 → 4 → 5 → 6 → 5 → 10 → EXIT` | L232→L233 (Đúng); L233→L236 (Sai); L246→L247 (lặp); L246→L253 (thoát vòng lặp) |
| P2 | U170-WB-02 | `START → 1 → 7 → 8 → EXIT` | L232→L248 (Sai); L248→L249 (Đúng) |
| P3 | U170-WB-03 | `START → 1 → 2 → 3 → EXIT` | L232→L233 (Đúng); L233→L234 (Đúng) |
| P4 | U170-WB-04 | `START → 1 → 7 → 9 → EXIT` | L232→L248 (Sai); L248→L251 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U170-WB-01 | P1 | Kịch bản dựng trong test: event live post activate success with extra messages | assert response.status_code == 302; assert successes == ["This event is now public.", "Extra 1", "Extra 2"] | L232→L233 (Đúng); L233→L236 (Sai); L246→L247 (lặp); L246→L253 (thoát vòng lặp) | Pass |
| U170-WB-02 | P2 | Kịch bản dựng trong test: event live post deactivate already hidden | assert response.status_code == 302; assert successes == ["This event was already hidden."] | L232→L248 (Sai); L248→L249 (Đúng) | Pass |
| U170-WB-03 | P3 | Kịch bản dựng trong test: event live post activate already public | assert response.status_code == 302; assert response.url == "/orga/event/"; assert recorded == ["This event was already live."] | L232→L233 (Đúng); L233→L234 (Đúng) | Pass |
| U170-WB-04 | P4 | Kịch bản dựng trong test: event live post deactivate public event | assert response.status_code == 302; assert deactivated == [(request.event, request.user)]; assert successes == ["This event is now hidden."] | L232→L248 (Sai); L248→L251 (Sai) | Pass |
