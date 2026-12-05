# U121 · `filter_recipients` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 79–99)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U121_filter_recipients.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U121-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → EXIT` | L86→L87 (Đúng); L86→L88 (Sai); L89→L94 (Đúng); L89→L99 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U121-WB-01 | P1 | Kịch bản dựng trong test: handles str empties and debug modes | assert filter_recipients("a@example.org") == ["a@example.org"]; assert filter_recipients(["", "a@localhost", "b@real.org"]) == [ "a@localhost", "b@real.org", ]; assert filter_recipients(["", "a@localhost", "b@example.com", "c@real.org"]) == [ "c@real.org" ] | L86→L87 (Đúng); L86→L88 (Sai); L89→L94 (Đúng); L89→L99 (Sai) | Pass |
