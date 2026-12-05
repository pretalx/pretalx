# U165 · `custom_domain_points_to_site` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/validators/event.py` (dòng 114–146)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U165_custom_domain_points_to_site.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 13`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U165-WB-01 | `START → 1 → 3 → 5 → 8 → EXIT` | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) |
| P2 | U165-WB-02 | `START → 1 → 2 → 1 → 3 → 4 → EXIT` | L121→L122 (Đúng); L121→L123 (Sai); L124→L125 (Đúng) |
| P3 | U165-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L121→L123 (Sai); L124→L126 (Sai); L126→L127 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U165-WB-01 | P1 | custom_resolution=('site.example.com', {'1.1.1.1'}); site_resolution=('site.example.com', {'2.2.2.2'}) | expected=True ¦ assert ( event_validators.custom_domain_points_to_site( "https://custom.example.com", custom_resolution=custom_resolution ) is expected ) | L121→L123 (Sai); L124→L126 (Sai); L126→L134 (Sai) | Pass |
| U165-WB-02 | P2 | Kịch bản dựng trong test: short circuits | assert event_validators.custom_domain_points_to_site("") is True; assert event_validators.custom_domain_points_to_site(None) is True; assert ( event_validators.custom_domain_points_to_site("https://custom.example.com") is True ) | L121→L122 (Đúng); L121→L123 (Sai); L124→L125 (Đúng) | Pass |
| U165-WB-03 | P3 | Kịch bản dựng trong test: handles unresolvable custom host | assert ( event_validators.custom_domain_points_to_site("https://custom.example.com:8443") is True ) | L121→L123 (Sai); L124→L126 (Sai); L126→L127 (Đúng) | Pass |
