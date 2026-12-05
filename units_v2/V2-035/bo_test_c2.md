# U035 · `orga_events` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/context_processors.py` (dòng 23–82)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U035_orga_events.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U035-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 11 → 12 → EXIT` | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L71 (Đúng) |
| P2 | U035-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 8 → 10 → 14 → EXIT` | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L45 (lặp); L44→L47 (thoát vòng lặp); L60→L80 (Sai) |
| P3 | U035-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L27→L30 (Sai); L30→L33 (Sai); L33→L34 (Đúng) |
| P4 | U035-WB-04 | `START → 1 → 2 → EXIT` | L27→L28 (Đúng) |
| P5 | U035-WB-05 | `START → 1 → 3 → 4 → EXIT` | L27→L30 (Sai); L30→L31 (Đúng) |
| P6 | U035-WB-06 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 11 → 13 → EXIT` | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L78 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U035-WB-01 | P1 | Kịch bản dựng trong test: creates child session for private custom domain with perm | assert store.created is True; assert store["pretalx_event_access_7"] == "parent-123"; assert result["new_session"] == "child-999"; … (+1 assert) | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L71 (Đúng) | Pass |
| U035-WB-02 | P2 | Kịch bản dựng trong test: populates event nav and skips child session without custom domain | assert result["nav_event"] == [{"label": "Dashboard"}]; assert result["nav_settings"] == [{"url": "/orga/event/settings/"}]; assert result["nav_settings_expanded"] is True; … (+3 assert) | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L45 (lặp); L44→L47 (thoát vòng lặp); L60→L80 (Sai) | Pass |
| U035-WB-03 | P3 | Kịch bản dựng trong test: collects nav global without event | assert result["nav_global"] == [{"label": "Events"}]; assert "nav_event" not in result | L27→L30 (Sai); L30→L33 (Sai); L33→L34 (Đúng) | Pass |
| U035-WB-04 | P4 | Kịch bản dựng trong test: returns empty outside orga path | assert context_processors.orga_events(request) == {} | L27→L28 (Đúng) | Pass |
| U035-WB-05 | P5 | Kịch bản dựng trong test: returns settings only when unauthenticated | assert list(result.keys()) == ["settings"] | L27→L30 (Sai); L30→L31 (Đúng) | Pass |
| U035-WB-06 | P6 | Kịch bản dựng trong test: reuses existing child session when store has key | assert store.created is False; assert result["new_session"] == "existing-child" | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L78 (Sai) | Pass |
