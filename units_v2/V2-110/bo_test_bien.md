# V2-110 · `ConfirmDialogMixin.dispatch` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 384–393)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_110_ConfirmDialogMixin_dispatch.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``response.status_code``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.use_confirm_dialog``, ``response.headers.get("Location")``, ``self._apply_dialog_templates(response)``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``response.status_code`` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `299`, `300`, `301`, `399`, `400` | Xét biên mạnh (OFAT) |
| ``self.use_confirm_dialog`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``response.headers.get("Location")`` | int / miền có thứ tự | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``self._apply_dialog_templates(response)`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-110-BVA-01 | Cận biên | `status_code = 299` (ngoài khoảng `[300, 400)`) | `use_confirm_dialog=True`, `Location="/next"`, `_apply_dialog_templates=False` | `view.dispatch(req)` | Không gọi `htmx_redirect`; trả về `response` gốc | Đúng như kết quả mong đợi | Pass |
| V2-110-BVA-02 | Biên | `status_code = 300` (biên dưới trong khoảng) | `use_confirm_dialog=True`, `Location="/next"` | `view.dispatch(req)` | Gọi `htmx_redirect("/next")` | Đúng như kết quả mong đợi | Pass |
| V2-110-BVA-03 | Cận biên | `status_code = 301` (cận biên dưới trong khoảng) | `use_confirm_dialog=True`, `Location="/next"` | `view.dispatch(req)` | Gọi `htmx_redirect("/next")` | Đúng như kết quả mong đợi | Pass |
| V2-110-BVA-04 | Biên | `status_code = 399` (biên trên trong khoảng) | `use_confirm_dialog=True`, `Location="/next"` | `view.dispatch(req)` | Gọi `htmx_redirect("/next")` | Đúng như kết quả mong đợi | Pass |
| V2-110-BVA-05 | Cận biên | `status_code = 400` (biên trên ngoài khoảng) | `use_confirm_dialog=True`, `Location="/next"`, `_apply_dialog_templates=False` | `view.dispatch(req)` | Không gọi `htmx_redirect`; trả về `response` gốc | Đúng như kết quả mong đợi | Pass |
