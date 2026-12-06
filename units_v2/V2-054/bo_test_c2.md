# V2-054 · `SessionMiddleware.process_response` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/domains.py` (dòng 29–69)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_054_SessionMiddleware_process_response.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 22`, `V(G) = 8`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-054-WB-01 | `START → 1 → 2 → 4 → EXIT` | L39→L40 (Đúng) |
| P2 | V2-054-WB-02 | `START → 1 → 2 → 5 → 6 → 7 → 14 → EXIT` | L39→L42 (Sai); L42→L43 (Đúng); L44→L69 (Sai) |
| P3 | V2-054-WB-03 | `START → 1 → 2 → 5 → 7 → 8 → 10 → 14 → EXIT` | L39→L42 (Sai); L42→L44 (Sai); L44→L45 (Đúng); L47→L53 (Sai); L53→L69 (Sai) |
| P4 | V2-054-WB-04 | `START → 1 → 2 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14 → EXIT` | L39→L42 (Sai); L42→L43 (Đúng); L44→L45 (Đúng); L47→L48 (Đúng); L53→L54 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-054-WB-01 | P1 | `test_process_response_deletes_cookie_when_session_empty_and_cookie_present` | mw = domains_mod.SessionMiddleware(lambda req: HttpResponse('ok')); session = SimpleNamespace(accessed=False, modified=False, is_empty=lambda: True); request = _make_request(session=session, cookies={settings.SESSION_CO… | assert settings.SESSION_COOKIE_NAME in result.cookies; assert result.cookies[settings.SESSION_COOKIE_NAME]['max-age'] == 0 | L39→L40 (Đúng) | Pass |
| V2-054-WB-02 | P2 | `test_process_response_accessed_not_modified_patches_vary_only` | settings.SESSION_SAVE_EVERY_REQUEST = False; mw = domains_mod.SessionMiddleware(lambda req: HttpResponse('ok')); session = SimpleNamespace(accessed=True, modified=False, is_empty=lambda: False) (+3 thiết lập) | assert 'Cookie' in result['Vary']; assert settings.SESSION_COOKIE_NAME not in result.cookies | L39→L42 (Sai); L42→L43 (Đúng); L44→L69 (Sai) | Pass |
| V2-054-WB-03 | P3 | `test_process_response_skips_save_on_500_status` | mw = domains_mod.SessionMiddleware(lambda req: HttpResponse('err', status=500)); saved = []; session = SimpleNamespace(accessed=False, modified=True, is_empty=lambda: False, get_expi… (+3 thiết lập) | assert saved == []; assert settings.SESSION_COOKIE_NAME not in result.cookies | L39→L42 (Sai); L42→L44 (Sai); L44→L45 (Đúng); L47→L53 (Sai); L53→L69 (Sai) | Pass |
| V2-054-WB-04 | P4 | `test_process_response_saves_and_sets_cookie_with_expiry_and_update_error` | mw = domains_mod.SessionMiddleware(lambda req: HttpResponse('ok')); created = []; session = SimpleNamespace(accessed=True, modified=True, is_empty=lambda: False, get_expir… (+4 thiết lập) | assert created == [True]; assert cookie.value == 'new-key'; assert cookie['domain'] == 'example.com' (+2 assert) | L39→L42 (Sai); L42→L43 (Đúng); L44→L45 (Đúng); L47→L48 (Đúng); L53→L54 (Đúng) | Pass |
