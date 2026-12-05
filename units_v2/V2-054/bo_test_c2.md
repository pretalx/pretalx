# U072 · `SessionMiddleware.process_response` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/domains.py` (dòng 29–69)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U072_SessionMiddleware_process_response.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 19`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U072-WB-01 | `START → 1 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → EXIT` | L39→L42 (Sai); L42→L43 (Đúng); L44→L45 (Đúng); L47→L48 (Đúng); L53→L54 (Đúng) |
| P2 | U072-WB-02 | `START → 1 → 4 → 6 → 7 → 9 → 13 → EXIT` | L39→L42 (Sai); L42→L44 (Sai); L44→L45 (Đúng); L47→L53 (Sai); L53→L69 (Sai) |
| P3 | U072-WB-03 | `START → 1 → 4 → 5 → 6 → 13 → EXIT` | L39→L42 (Sai); L42→L43 (Đúng); L44→L69 (Sai) |
| P4 | U072-WB-04 | `START → 1 → 3 → EXIT` | L39→L40 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U072-WB-01 | P1 | Kịch bản dựng trong test: saves and sets cookie with expiry and update error | assert created == [True]; assert cookie.value == "new-key"; assert cookie["domain"] == "example.com"; … (+2 assert) | L39→L42 (Sai); L42→L43 (Đúng); L44→L45 (Đúng); L47→L48 (Đúng); L53→L54 (Đúng) | Pass |
| U072-WB-02 | P2 | Kịch bản dựng trong test: skips save on 500 status | assert saved == []; assert settings.SESSION_COOKIE_NAME not in result.cookies | L39→L42 (Sai); L42→L44 (Sai); L44→L45 (Đúng); L47→L53 (Sai); L53→L69 (Sai) | Pass |
| U072-WB-03 | P3 | Kịch bản dựng trong test: accessed not modified patches vary only | assert "Cookie" in result["Vary"]; assert settings.SESSION_COOKIE_NAME not in result.cookies | L39→L42 (Sai); L42→L43 (Đúng); L44→L69 (Sai) | Pass |
| U072-WB-04 | P4 | Kịch bản dựng trong test: deletes cookie when session empty and cookie present | assert settings.SESSION_COOKIE_NAME in result.cookies; assert result.cookies[settings.SESSION_COOKIE_NAME]["max-age"] == 0 | L39→L40 (Đúng) | Pass |
