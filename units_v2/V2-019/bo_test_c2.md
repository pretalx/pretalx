# V2-019 · `EventMiddleware.__call__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/event.py` (dòng 59–112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_019_EventMiddleware___call.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 18`, `E = 25`, `V(G) = 9`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-019-WB-01 | `START → 1 → 3 → 4 → EXIT` | L77→L78 (Đúng) |
| P2 | V2-019-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L77→L80 (Sai); L82→L88 (Đúng); L91→L92 (Đúng) |
| P3 | V2-019-WB-03 | `START → 1 → 3 → 5 → 8 → 9 → 10 → EXIT` | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L103 (Đúng) |
| P4 | V2-019-WB-04 | `START → 1 → 3 → 5 → 8 → 9 → 11 → 12 → 14 → 15 → 16 → EXIT` | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L104 (Sai); L104→L105 (Đúng); L110→L111 (Đúng) |
| P5 | V2-019-WB-05 | `START → 1 → 3 → 5 → 6 → 8 → 11 → 12 → 14 → 16 → EXIT` | L77→L80 (Sai); L82→L88 (Đúng); L91→L94 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L110→L112 (Sai) |
| P6 | V2-019-WB-06 | `START → 1 → 3 → 5 → 8 → 11 → 13 → 14 → 16 → EXIT` | L77→L80 (Sai); L82→L94 (Sai); L100→L104 (Sai); L104→L108 (Sai); L110→L112 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-019-WB-01 | P1 | `test_call_returns_early_on_domain_redirect` | mw = event_mod.EventMiddleware(lambda req: HttpResponse('ok')); request = _make_request('/event/'); early_resp = HttpResponse('redirect', status=302) | assert mw(request) is early_resp | L77→L78 (Đúng) | Pass |
| V2-019-WB-02 | P2 | `test_call_plugin_visibility_check_raises_404_when_not_in_event_plugins` | mw = event_mod.EventMiddleware(lambda req: HttpResponse('ok')); request = _make_request('/e/p/myplugin/'); mw(request) | Ném ngoại lệ (pytest.raises(Http404)) | L77→L80 (Sai); L82→L88 (Đúng); L91→L92 (Đúng) | Pass |
| V2-019-WB-03 | P3 | `test_call_orga_url_early_response_updates_csp` | mw = event_mod.EventMiddleware(lambda req: HttpResponse('ok')); request = _make_request('/orga/event/'); orga_resp = HttpResponse('login', status=302) (+2 thiết lập) | assert result is orga_resp; assert csp_calls == [orga_resp] | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L103 (Đúng) | Pass |
| V2-019-WB-04 | P4 | `test_call_orga_url_none_with_event_scope_and_exempt_cors` | resp = HttpResponse('ok'); mw = event_mod.EventMiddleware(lambda req: resp); request = _make_request('/e/schedule/export/') (+3 thiết lập) | assert result is resp; assert scoped == [{'event': ev}]; assert result['Access-Control-Allow-Origin'] == '*' | L77→L80 (Sai); L82→L94 (Sai); L100→L101 (Đúng); L102→L104 (Sai); L104→L105 (Đúng); L110→L111 (Đúng) | Pass |
| V2-019-WB-05 | P5 | `test_call_plugin_visible_and_non_exempt_preserves_existing_cors` | resp = HttpResponse('ok'); resp['Access-Control-Allow-Origin'] = 'https://custom.example'; mw = event_mod.EventMiddleware(lambda req: resp) (+3 thiết lập) | assert result['Access-Control-Allow-Origin'] == 'https://custom.example' | L77→L80 (Sai); L82→L88 (Đúng); L91→L94 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L110→L112 (Sai) | Pass |
| V2-019-WB-06 | P6 | `test_call_without_event_and_non_orga_calls_get_response_directly` | resp = HttpResponse('plain'); mw = event_mod.EventMiddleware(lambda req: resp); request = _make_request('/') (+1 thiết lập) | assert result is resp; assert 'Access-Control-Allow-Origin' not in result | L77→L80 (Sai); L82→L94 (Sai); L100→L104 (Sai); L104→L108 (Sai); L110→L112 (Sai) | Pass |
