# U193 · `get_client_ip` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 41–58)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U193_get_client_ip.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 9`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U193-WB-01 | `START → 1 → 2 → 3 → 4 → EXIT` | L50→L51 (Đúng); L52→L53 (Đúng); L56→L57 (Đúng) |
| P2 | U193-WB-02 | `START → 1 → 5 → EXIT` | L50→L58 (Sai) |
| P3 | U193-WB-03 | `START → 1 → 2 → 5 → EXIT` | L50→L51 (Đúng); L52→L58 (Sai) |
| P4 | U193-WB-04 | `START → 1 → 2 → 3 → 5 → EXIT` | L50→L51 (Đúng); L52→L53 (Đúng); L56→L58 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U193-WB-01 | P1 | trusted_proxy_count=2; forwarded_for='1.1.1.1, 2.2.2.2, 3.3.3.3'; remote_addr='9.9.9.9' | expected='2.2.2.2' ¦ assert auth_forms.get_client_ip(request) == expected | L50→L51 (Đúng); L52→L53 (Đúng); L56→L57 (Đúng) | Pass |
| U193-WB-02 | P2 | trusted_proxy_count=0; forwarded_for='1.1.1.1, 2.2.2.2'; remote_addr='9.9.9.9' | expected='9.9.9.9' ¦ assert auth_forms.get_client_ip(request) == expected | L50→L58 (Sai) | Pass |
| U193-WB-03 | P3 | trusted_proxy_count=1; forwarded_for=None; remote_addr='9.9.9.9' | expected='9.9.9.9' ¦ assert auth_forms.get_client_ip(request) == expected | L50→L51 (Đúng); L52→L58 (Sai) | Pass |
| U193-WB-04 | P4 | trusted_proxy_count=2; forwarded_for='1.1.1.1'; remote_addr='9.9.9.9' | expected='9.9.9.9' ¦ assert auth_forms.get_client_ip(request) == expected | L50→L51 (Đúng); L52→L53 (Đúng); L56→L58 (Sai) | Pass |
