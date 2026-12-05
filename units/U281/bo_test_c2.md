# U281 · `_is_samesite_referer` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/redirect.py` (dòng 17–28)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U281_is_samesite_referer.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U281-WB-01 | `START → 1 → 3 → 4 → EXIT` | L19→L22 (Sai); L25→L26 (Đúng) |
| P2 | U281-WB-02 | `START → 1 → 2 → EXIT` | L19→L20 (Đúng) |
| P3 | U281-WB-03 | `START → 1 → 3 → 5 → EXIT` | L19→L22 (Sai); L25→L28 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U281-WB-01 | P1 | referer='/relative/path' | expected=False ¦ assert _is_samesite_referer(request) is expected | L19→L22 (Sai); L25→L26 (Đúng) | Pass |
| U281-WB-02 | P2 | referer=None | expected=False ¦ assert _is_samesite_referer(request) is expected | L19→L20 (Đúng) | Pass |
| U281-WB-03 | P3 | referer='http://evil.example/other/' | expected=False ¦ assert _is_samesite_referer(request) is expected | L19→L22 (Sai); L25→L28 (Sai) | Pass |
