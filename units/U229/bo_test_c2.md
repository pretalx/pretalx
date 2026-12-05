# U229 · `JsonSubfieldMixin._apply_json_subfields` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/mixins.py` (dòng 58–67)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U229_JsonSubfieldMixin__apply_json_subfields.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U229-WB-01 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → EXIT` | L60→L61 (lặp); L60→L67 (thoát vòng lặp); L61→L62 (Đúng); L61→L63 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U229-WB-01 | P1 | Kịch bản dựng trong test: json subfield mixin apply json subfields | assert touched == {"payload"}; assert instance.payload == {"a": "new-a"} | L60→L61 (lặp); L60→L67 (thoát vòng lặp); L61→L62 (Đúng); L61→L63 (Sai) | Pass |
