# U188 · `validate_attendee_signup_settings` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/validators/event.py` (dòng 26–39)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U188_validate_attendee_signup_settings.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 13`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U188-WB-01 | `START → 1 → 2 → 1 → 3 → 5 → 7 → 8 → 7 → EXIT` | L27→L28 (Đúng); L27→L29 (Sai); L29→L33 (Sai); L34→L38 (Sai); L38→L39 (lặp); L38→thoát hàm (thoát vòng lặp) |
| P2 | U188-WB-02 | `START → 1 → 3 → 4 → EXIT` | L27→L29 (Sai); L29→L30 (Đúng) |
| P3 | U188-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L27→L29 (Sai); L29→L33 (Sai); L34→L35 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U188-WB-01 | P1 | Kịch bản dựng trong test: accepts none and valid domains | assert event_validators.validate_attendee_signup_settings(None) is None; assert event_validators.validate_attendee_signup_settings({}) is None; assert validated == ["example.com", "sub.example.org"] | L27→L28 (Đúng); L27→L29 (Sai); L29→L33 (Sai); L34→L38 (Sai); L38→L39 (lặp); L38→thoát hàm (thoát vòng lặp) | Pass |
| U188-WB-02 | P2 | value='invalid'; code='not_dict' | assert exc_info.value.code == code; ném ValidationError | L27→L29 (Sai); L29→L30 (Đúng) | Pass |
| U188-WB-03 | P3 | value={'signup_domains': 'example.com'}; code='domains_not_list' | assert exc_info.value.code == code; ném ValidationError | L27→L29 (Sai); L29→L33 (Sai); L34→L35 (Đúng) | Pass |
