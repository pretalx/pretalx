# U119 · `form_errors` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/form_errors.py` (dòng 28–52)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U119_form_errors.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U119-WB-01 | `START → 2 → 3 → 2 → 8 → 3 → 4 → 3 → 5 → 6 → 2 → 6 → 7 → EXIT` | L39→L40 (lặp); L39→L47 (thoát vòng lặp); L41→L42 (Đúng); L41→L44 (Sai); L45→L39 (thoát vòng lặp); L45→L46 (lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U119-WB-01 | P1 | Kịch bản dựng trong test: collects form formset hidden and visible errors | assert result["errors"] == ["form error", "hidden error", "formset error"]; assert result["field_errors"] == [visible_err]; assert regular_form.error_summary_rendered is True; … (+1 assert) | L39→L40 (lặp); L39→L47 (thoát vòng lặp); L41→L42 (Đúng); L41→L44 (Sai); L45→L39 (thoát vòng lặp); L45→L46 (lặp) | Pass |
