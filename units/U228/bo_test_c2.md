# U228 · `AvailabilitiesField._parse_availabilities_json` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 574–598)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U228_AvailabilitiesField__parse_availabilities_json.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U228-WB-01 | `START → 1 → 4 → 5 → EXIT` | L583→L589 (Sai); L590→L591 (Đúng) |
| P2 | U228-WB-02 | `START → 1 → 3 → EXIT` | L583→L584 (Đúng) |
| P3 | U228-WB-03 | `START → 1 → 4 → 6 → EXIT` | L583→L589 (Sai); L590→L598 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U228-WB-01 | P1 | raw_json='{"availabilities": "not-a-list"}' | expected_code='invalid_format' ¦ assert exc.value.code == expected_code; ném ValidationError | L583→L589 (Sai); L590→L591 (Đúng) | Pass |
| U228-WB-02 | P2 | raw_json='[1, 2, 3]' | expected_code='invalid_format' ¦ assert exc.value.code == expected_code; ném ValidationError | L583→L584 (Đúng) | Pass |
| U228-WB-03 | P3 | Kịch bản dựng trong test: availabilities field parse availabilities json valid | assert result == [{"start": "2025-01-01"}] | L583→L589 (Sai); L590→L598 (Sai) | Pass |
