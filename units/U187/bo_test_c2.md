# U187 · `validate_key` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/text/css.py` (dòng 112–130)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U187_validate_key.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 12`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U187-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → EXIT → 5 → 4 → EXIT` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) |
| P2 | U187-WB-02 | `START → 1 → 2 → EXIT` | L113→L114 (Đúng) |
| P3 | U187-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L117→L120 (Đúng) |
| P4 | U187-WB-04 | `START → 1 → 3 → 7 → EXIT` | L113→L115 (Sai); L115→L126 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U187-WB-01 | P1 | key='border-top'; value='1px solid black' | assert validate_key(key=key, style={key: value}) is None | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) | Pass |
| U187-WB-02 | P2 | Kịch bản dựng trong test: allows acceptable css property | assert validate_key(key="color", style={"color": "red"}) is None | L113→L114 (Đúng) | Pass |
| U187-WB-03 | P3 | Kịch bản dựng trong test: rejects disallowed attribute in prefixed property | assert "expression(1)" in str(exc_info.value); assert "border-radius" in str(exc_info.value); ném ValidationError | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L117→L120 (Đúng) | Pass |
| U187-WB-04 | P4 | Kịch bản dựng trong test: rejects disallowed css property | assert "position" in str(exc_info.value); ném ValidationError | L113→L115 (Sai); L115→L126 (Sai) | Pass |
