# V2-110 · `ConfirmDialogMixin.dispatch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 384–393)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_110_ConfirmDialogMixin_dispatch.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.use_confirm_dialog` | P1: `False`; P2: `True` | — | không có biên (bool) |
| `response.status_code` | P1: `< 300` (vd. 200); P2: `[300, 400)` (vd. 302); P3: `>= 400` (vd. 400) | — | `299`, `300`, `301`, `399`, `400` |
| `response.headers.get("Location")` | P1: có URL khác rỗng; P2: không có / rỗng | — | không có biên |
| `self._apply_dialog_templates(response)` | P1: `True`; P2: `False` | — | không có biên (bool) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-110-BB-01 | `use_confirm_dialog`: P1 (`False`) | `super().dispatch` trả về `HttpResponse(status=302)` có `Location=/next` | `view.dispatch(req)` | Trả về nguyên `response` (không gọi `htmx_redirect`, không đặt `Pretalx-Dialog`) | Đúng như kết quả mong đợi | Pass |
| V2-110-BB-02 | `use_confirm_dialog`: P2; `status_code`: P2 (`302`); `Location`: P1 (`/done`) | `super().dispatch` trả về 302 với `Location="/done"` | `view.dispatch(req)` | Trả về kết quả của `htmx_redirect("/done")` | Đúng như kết quả mong đợi | Pass |
| V2-110-BB-03 | `use_confirm_dialog`: P2; `status_code`: P2 (`302`); `Location`: P2 (không có); `_apply_dialog_templates`: P1 (`True`) | 302 không có header `Location` | `view.dispatch(req)` | Không gọi `htmx_redirect`; đặt `response["Pretalx-Dialog"] == "1"` và trả về `response` | Đúng như kết quả mong đợi | Pass |
| V2-110-BB-04 | `use_confirm_dialog`: P2; `status_code`: P1 (`200`); `_apply_dialog_templates`: P1 (`True`) | `super().dispatch` trả về 200 | `view.dispatch(req)` | Đặt `response["Pretalx-Dialog"] == "1"` và trả về `response` | Đúng như kết quả mong đợi | Pass |
| V2-110-BB-05 | `use_confirm_dialog`: P2; `status_code`: P3 (`400`); `_apply_dialog_templates`: P2 (`False`) | `super().dispatch` trả về 400 có `Location="/x"` | `view.dispatch(req)` | Không gọi `htmx_redirect`, không đặt `"Pretalx-Dialog"`, trả về `response` | Đúng như kết quả mong đợi | Pass |
