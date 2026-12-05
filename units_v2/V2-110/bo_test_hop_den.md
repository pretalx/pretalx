# Bộ kiểm thử Hộp đen hợp nhất — V2-110 (`ConfirmDialogMixin.dispatch`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_110_ConfirmDialogMixin_dispatch.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `response.status_code` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `299`, `300`, `301`, `399`, `400`.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.use_confirm_dialog`, `response.headers.get('Location')`, `self._apply_dialog_templates(response)`, `response.headers.get("Location")`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.use_confirm_dialog` | bool | Norm (mặc định hợp lệ) | P1: False; P2: True | — | Không có biên số – chỉ phân hoạch |
| `response.status_code` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: < 300 (vd. 200); P2: [300, 400) (vd. 302); P3: >= 400 (vd. 400) | — | `299`, `300`, `301`, `399`, `400` |
| `response.headers.get('Location')` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: có URL khác rỗng; P2: không có / rỗng | — | không có biên |
| `self._apply_dialog_templates(response)` | bool | Norm (mặc định hợp lệ) | P1: True; P2: False | — | Không có biên số – chỉ phân hoạch |
| `response.headers.get("Location")` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-110-BB-01` | Phân hoạch | use_confirm_dialog: P1 (False) | super().dispatch trả về 302 có Location=/next | view.dispatch(req) | Trả về nguyên response (không gọi htmx_redirect, không đặt Pretalx-Dialog) | Đúng như kết quả mong đợi | **Pass** |
| `V2-110-BB-02` | Phân hoạch | use_confirm_dialog: P2; status_code: P2 (302); Location: P1 (/done) | super().dispatch trả về 302 với Location='/done' | view.dispatch(req) | Trả về kết quả của htmx_redirect('/done') | Đúng như kết quả mong đợi | **Pass** |
| `V2-110-BB-03` | Phân hoạch | use_confirm_dialog: P2; status_code: P2 (302); Location: P2 (không có); _apply: P1 (True) | 302 không có header Location | view.dispatch(req) | Không gọi htmx_redirect; đặt response['Pretalx-Dialog'] == '1' và trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-110-BB-04` | Phân hoạch | use_confirm_dialog: P2; status_code: P1 (200); _apply: P1 (True) | super().dispatch trả về 200 | view.dispatch(req) | Đặt response['Pretalx-Dialog'] == '1' và trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-110-BB-05` | Phân hoạch | use_confirm_dialog: P2; status_code: P3 (400); _apply: P2 (False) | super().dispatch trả về 400 có Location='/x' | view.dispatch(req) | Không gọi htmx_redirect, không đặt Pretalx-Dialog, trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-110-BVA-01` | Cận biên | status_code = 299 (ngoài khoảng [300; 400)) | use_confirm_dialog=True, Location='/next', _apply_dialog_templates=False | view.dispatch(req) | Không gọi htmx_redirect; trả về response gốc | Đúng như kết quả mong đợi | **Pass** |
| `V2-110-BVA-02` | Biên | status_code = 300 (biên dưới trong khoảng) | use_confirm_dialog=True, Location='/next' | view.dispatch(req) | Gọi htmx_redirect('/next') | Đúng như kết quả mong đợi | **Pass** |
| `V2-110-BVA-03` | Cận biên | status_code = 301 (cận biên dưới trong khoảng) | use_confirm_dialog=True, Location='/next' | view.dispatch(req) | Gọi htmx_redirect('/next') | Đúng như kết quả mong đợi | **Pass** |
| `V2-110-BVA-04` | Biên | status_code = 399 (biên trên trong khoảng) | use_confirm_dialog=True, Location='/next' | view.dispatch(req) | Gọi htmx_redirect('/next') | Đúng như kết quả mong đợi | **Pass** |
| `V2-110-BVA-05` | Cận biên | status_code = 400 (biên trên ngoài khoảng) | use_confirm_dialog=True, Location='/next', _apply_dialog_templates=False | view.dispatch(req) | Không gọi htmx_redirect; trả về response gốc | Đúng như kết quả mong đợi | **Pass** |
