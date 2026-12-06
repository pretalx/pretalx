# V2-035 · `orga_events` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/context_processors.py` (dòng 23–82)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_035_orga_events.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-035-WB-01 | `START → 1 → 2 → EXIT` | L27→L28 (Đúng) |
| P2 | V2-035-WB-02 | `START → 1 → 3 → 4 → EXIT` | L27→L30 (Sai); L30→L31 (Đúng) |
| P3 | V2-035-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L27→L30 (Sai); L30→L33 (Sai); L33→L34 (Đúng) |
| P4 | V2-035-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 8 → 10 → 14 → EXIT` | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L45 (lặp); L44→L47 (thoát vòng lặp); L60→L80 (Sai) |
| P5 | V2-035-WB-05 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 11 → 12 → 14 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 10 → 14 → EXIT` | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L71 (Đúng) |
| P6 | V2-035-WB-06 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 11 → 13 → 14 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 10 → 14 → EXIT` | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L78 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-035-WB-01 | P1 | `test_orga_events_returns_empty_outside_orga_path` | request = RequestFactory().get('/agenda/') | assert context_processors.orga_events(request) == {} | L27→L28 (Đúng) | Pass |
| V2-035-WB-02 | P2 | `test_orga_events_returns_settings_only_when_unauthenticated` | request = RequestFactory().get('/orga/'); request.user = SimpleNamespace(is_authenticated=False); result = context_processors.orga_events(request) | assert list(result.keys()) == ['settings'] | L27→L30 (Sai); L30→L31 (Đúng) | Pass |
| V2-035-WB-03 | P3 | `test_orga_events_collects_nav_global_without_event` | request = RequestFactory().get('/orga/'); request.user = SimpleNamespace(is_authenticated=True); result = context_processors.orga_events(request) | assert result['nav_global'] == [{'label': 'Events'}]; assert 'nav_event' not in result | L27→L30 (Sai); L30→L33 (Sai); L33→L34 (Đúng) | Pass |
| V2-035-WB-04 | P4 | `test_orga_events_populates_event_nav_and_skips_child_session_without_custom_domain` | request = RequestFactory().get('/orga/event/settings/'); request.user = SimpleNamespace(is_authenticated=True, has_perm=lambda p, e: False); request.event = SimpleNamespace(pk=1, custom_domain=None, is_public=True) (+1 … | assert result['nav_event'] == [{'label': 'Dashboard'}]; assert result['nav_settings'] == [{'url': '/orga/event/settings/'}]; assert result['nav_settings_expanded'] is True (+3 assert) | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L45 (lặp); L44→L47 (thoát vòng lặp); L60→L80 (Sai) | Pass |
| V2-035-WB-05 | P5 | `test_orga_events_creates_child_session_for_private_custom_domain_with_perm` | request = RequestFactory().get('/orga/event/'); request.user = SimpleNamespace(is_authenticated=True, has_perm=lambda perm, event: perm =…; request.event = SimpleNamespace(pk=7, custom_domain='https://conf.test', is_pub… | assert store.created is True; assert store['pretalx_event_access_7'] == 'parent-123'; assert result['new_session'] == 'child-999' (+1 assert) | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L71 (Đúng) | Pass |
| V2-035-WB-06 | P6 | `test_orga_events_reuses_existing_child_session_when_store_has_key` | request = RequestFactory().get('/orga/event/'); request.user = SimpleNamespace(is_authenticated=True, has_perm=lambda perm, event: perm =…; request.event = SimpleNamespace(pk=7, custom_domain='https://conf.test', is_pub… | assert store.created is False; assert result['new_session'] == 'existing-child' | L27→L30 (Sai); L30→L33 (Sai); L33→L43 (Sai); L44→L47 (thoát vòng lặp); L60→L67 (Đúng); L70→L78 (Sai) | Pass |
