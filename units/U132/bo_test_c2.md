# U132 · `get_language_from_query` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/locale.py` (dòng 22–38)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U132_get_language_from_query.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 9`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U132-WB-01 | `START → 1 → 2 → 4 → 5 → EXIT` | L24→L25 (Đúng); L26→L36 (Sai); L36→L37 (Đúng) |
| P2 | U132-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L24→L25 (Đúng); L26→L27 (Đúng); L36→thoát hàm (Sai) |
| P3 | U132-WB-03 | `START → 1 → EXIT` | L24→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U132-WB-01 | P1 | Kịch bản dựng trong test: exact supported match sets cookie | assert result == "de"; assert request.COOKIES[settings.LANGUAGE_COOKIE_NAME] == "de" | L24→L25 (Đúng); L26→L36 (Sai); L36→L37 (Đúng) | Pass |
| U132-WB-02 | P2 | Kịch bản dựng trong test: unsupported returns none | assert result is None; assert settings.LANGUAGE_COOKIE_NAME not in request.COOKIES | L24→L25 (Đúng); L26→L27 (Đúng); L36→thoát hàm (Sai) | Pass |
| U132-WB-03 | P3 | Kịch bản dựng trong test: returns none without param | assert locale_mod.get_language_from_query(request, ["en", "de"]) is None | L24→thoát hàm (Sai) | Pass |
