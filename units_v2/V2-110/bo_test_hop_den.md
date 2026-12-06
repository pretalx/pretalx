# Kiểm thử Hộp đen hợp nhất — V2-110 (`ConfirmDialogMixin.dispatch`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_110_ConfirmDialogMixin_dispatch.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mã trạng thái phản hồi (response.status_code) | Số nguyên (bước nhảy 1) | 302 | 299, 300, 301 (quanh biên dưới 300); 398, 399, 400 (quanh biên trên 399) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Cờ bật hộp thoại xác nhận (self.use_confirm_dialog), Header Location của phản hồi (response.headers.get('Location')), Kết quả áp dụng mẫu hộp thoại (_apply_dialog_templates).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Cờ bật hộp thoại xác nhận (self.use_confirm_dialog) | P1: False; P2: True | — |
| Mã trạng thái phản hồi (response.status_code) | P1: dưới 300 (vd 200); P2: từ 300 đến 399 (vd 302); P3: từ 400 trở lên (vd 400) | — |
| Header Location của phản hồi (response.headers.get('Location')) | P1: có URL khác rỗng; P2: không có hoặc rỗng | — |
| Kết quả áp dụng mẫu hộp thoại (_apply_dialog_templates) | P1: True; P2: False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
| `V2-110-BVA-06` | Cận biên | status_code = 398 (cận biên dưới mốc 399 trong khoảng) | use_confirm_dialog=True, Location='/next' | view.dispatch(req) | Gọi htmx_redirect('/next') | Đúng như kết quả mong đợi | **Pass** |
