# U130 · `LocaleSet.get` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/locale.py` (dòng 17–42)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U130_LocaleSet_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U130-WB-01 | `START → 1 → 2 → 3 → 5 → EXIT` | L21→L22 (Đúng); L22→L23 (Đúng); L26→L30 (Sai) |
| P2 | U130-WB-02 | `START → 1 → 6 → EXIT` | L21→L42 (Sai) |
| P3 | U130-WB-03 | `START → 1 → 2 → 5 → EXIT` | L21→L22 (Đúng); L22→L30 (Sai) |
| P4 | U130-WB-04 | `START → 1 → 2 → 3 → 4 → EXIT` | L21→L22 (Đúng); L22→L23 (Đúng); L26→L27 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U130-WB-01 | P1 | Kịch bản dựng trong test: locale set get updates authenticated user without event | assert resp.status_code == 302; assert request.user.locale == valid_locale; assert saved["user"] == 1; … (+1 assert) | L21→L22 (Đúng); L22→L23 (Đúng); L26→L30 (Sai) | Pass |
| U130-WB-02 | P2 | Kịch bản dựng trong test: locale set get ignores invalid locale | assert resp.status_code == 302; assert resp["Location"] == "/next/"; assert settings.LANGUAGE_COOKIE_NAME not in resp.cookies; … (+1 assert) | L21→L42 (Sai) | Pass |
| U130-WB-03 | P3 | Kịch bản dựng trong test: locale set get sets cookie for anonymous user | assert resp.status_code == 302; assert resp["Location"] == "/"; assert resp.cookies[settings.LANGUAGE_COOKIE_NAME].value == valid_locale; … (+1 assert) | L21→L22 (Đúng); L22→L30 (Sai) | Pass |
| U130-WB-04 | P4 | Kịch bản dựng trong test: locale set get updates speaker profile and uses fallback utc | assert resp.status_code == 302; assert request.user.locale == valid_locale; assert profile.locale == valid_locale; … (+3 assert) | L21→L22 (Đúng); L22→L23 (Đúng); L26→L27 (Đúng) | Pass |
