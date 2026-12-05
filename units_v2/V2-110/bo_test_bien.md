# V2-110 · `ConfirmDialogMixin.dispatch` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 384–393)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_110_ConfirmDialogMixin_dispatch.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-110-BVA-01 | Cận biên | `status_code = 299` (ngoài khoảng `[300, 400)`) | `use_confirm_dialog=True`, `Location="/next"`, `_apply_dialog_templates=False` | `view.dispatch(req)` | Không gọi `htmx_redirect`; trả về `response` gốc | Đúng như kết quả mong đợi | Pass |
| V2-110-BVA-02 | Biên | `status_code = 300` (biên dưới trong khoảng) | `use_confirm_dialog=True`, `Location="/next"` | `view.dispatch(req)` | Gọi `htmx_redirect("/next")` | Đúng như kết quả mong đợi | Pass |
| V2-110-BVA-03 | Cận biên | `status_code = 301` (cận biên dưới trong khoảng) | `use_confirm_dialog=True`, `Location="/next"` | `view.dispatch(req)` | Gọi `htmx_redirect("/next")` | Đúng như kết quả mong đợi | Pass |
| V2-110-BVA-04 | Biên | `status_code = 399` (biên trên trong khoảng) | `use_confirm_dialog=True`, `Location="/next"` | `view.dispatch(req)` | Gọi `htmx_redirect("/next")` | Đúng như kết quả mong đợi | Pass |
| V2-110-BVA-05 | Cận biên | `status_code = 400` (biên trên ngoài khoảng) | `use_confirm_dialog=True`, `Location="/next"`, `_apply_dialog_templates=False` | `view.dispatch(req)` | Không gọi `htmx_redirect`; trả về `response` gốc | Đúng như kết quả mong đợi | Pass |
