# V2-273 · `CRUDView.form_handler` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 391–398)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_273_CRUDView_form_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-273-WB-01 | `START → 1 → 2 → EXIT` | L396→L397 (Đúng) |
| P2 | V2-273-WB-02 | `START → 1 → 3 → EXIT` | L396→L398 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-273-WB-01 | P1 | `test_c2_branch_L396_L397_form_valid` | _stub_atomic(monkeypatch); form = SimpleNamespace(is_valid=lambda: True); sentinel = object() (+2 thiết lập) | assert CRUDView.form_handler(view, request) is sentinel; view.form_valid.assert_called_once_with(form); view.form_invalid.assert_not_called() | L396→L397 (Đúng) | Pass |
| V2-273-WB-02 | P2 | `test_c2_branch_L396_L398_form_invalid` | _stub_atomic(monkeypatch); form = SimpleNamespace(is_valid=lambda: False); sentinel = object() (+2 thiết lập) | assert CRUDView.form_handler(view, request) is sentinel; view.form_invalid.assert_called_once_with(form); view.form_valid.assert_not_called() | L396→L398 (Sai) | Pass |
