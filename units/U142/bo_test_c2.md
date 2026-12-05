# U142 · `get_used_placeholders` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 372–384)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U142_get_used_placeholders.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U142-WB-01 | `START → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → 8 → 9 → 10 → 9 → 11 → EXIT` | L373→L375 (Sai); L375→L376 (Đúng); L375→L377 (Sai); L377→L378 (Đúng); L377→L379 (Sai); L379→L380 (Đúng); L381→L382 (lặp); L381→L383 (thoát vòng lặp) |
| P2 | U142-WB-02 | `START → 1 → 2 → EXIT` | L373→L374 (Đúng) |
| P3 | U142-WB-03 | `START → 1 → 3 → 5 → 7 → 12 → EXIT` | L373→L375 (Sai); L375→L377 (Sai); L377→L379 (Sai); L379→L384 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U142-WB-01 | P1 | text=namespace(data={'en': 'Hi {a}', 'de': 'Hallo {b}'}) | expected={'a', 'b'} ¦ assert get_used_placeholders(text) == expected | L373→L375 (Sai); L375→L376 (Đúng); L375→L377 (Sai); L377→L378 (Đúng); L377→L379 (Sai); L379→L380 (Đúng); L381→L382 (lặp); L381→L383 (thoát vòng lặp) | Pass |
| U142-WB-02 | P2 | text='' | expected=set() ¦ assert get_used_placeholders(text) == expected | L373→L374 (Đúng) | Pass |
| U142-WB-03 | P3 | text=12345 | expected=set() ¦ assert get_used_placeholders(text) == expected | L373→L375 (Sai); L375→L377 (Sai); L377→L379 (Sai); L379→L384 (Sai) | Pass |
