# V2-146 · `CssWidget.get_context` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 197–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_146_CssWidget_get_context.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B4', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B4', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B2', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-146-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L201→L202 (Đúng); L202→L205 (lặp); L202→L206 (thoát vòng lặp) |
| P2 | V2-146-WB-02 | `START → 1 → 4 → EXIT` | L201→L206 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-146-WB-01 | P1 | `test_c2_widget_id_with_two_subwidgets` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_146_CssWidget_get_context.py` | L201→L202 (Đúng); L202→L205 (lặp); L202→L206 (thoát vòng lặp) | Pass |
| V2-146-WB-02 | P2 | `test_c2_no_widget_id` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_146_CssWidget_get_context.py` | L201→L206 (Sai) | Pass |
