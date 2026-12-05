# Kiểm thử Hộp đen hợp nhất — V2-326 (`RecoverView.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_326_RecoverView_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.tham số bổ sung.get('token') | P1: token hợp lệ (change_password_after_reset trả về True) → messages.success + super().form_valid(form) | P2: token không hợp lệ / hết hạn / thiếu (None) (change_password_after_reset trả về False) → trả về self.token_invalid() |
| Form.cleaned_data['password'] | P1: chuỗi mật khẩu mới hợp lệ truyền vào change_password_after_reset | không có phân hoạch lỗi tại unit này (đã qua form validation) |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-326-BB-01` | Phân hoạch | token: P1; password: P1 | self.kwargs = {'token': 'valid-tok'}; stub change_password_after_reset -> True; stub super().form_valid -> resp | view.form_valid(form(password='NewPass123')) | Gọi change_password_after_reset('valid-tok', 'NewPass123'), gọi messages.success(request, phrases.cfp.auth_reset_success), trả về resp | Đúng như kết quả mong đợi | **Pass** |
| `V2-326-BB-02` | Phân hoạch | token: P2 (invalid); password: P1 | self.kwargs = {'token': 'bad-tok'}; stub change_password_after_reset -> False | view.form_valid(form(password='NewPass123')) | Trả về self.token_invalid(), không gọi messages.success và không gọi super().form_valid | Đúng như kết quả mong đợi | **Pass** |
| `V2-326-BB-03` | Phân hoạch | token: P2 (missing); password: P1 | self.kwargs = {}; stub change_password_after_reset -> False | view.form_valid(form(password='NewPass123')) | Gọi change_password_after_reset(None, 'NewPass123') và trả về self.token_invalid() | Đúng như kết quả mong đợi | **Pass** |
