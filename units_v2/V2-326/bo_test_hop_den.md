# Bộ kiểm thử Hộp đen hợp nhất — V2-326 (`RecoverView.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/auth.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_326_RecoverView_form_valid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.kwargs.get('token')`, `form.cleaned_data['password']`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.kwargs.get('token')` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: token hợp lệ (change_password_after_reset trả về True) → messages.success + super().form_valid(form) | P2: token không hợp lệ / hết hạn / thiếu (None) (change_password_after_reset trả về False) → trả về self.token_invalid() | không có biên số – chỉ phân hoạch |
| `form.cleaned_data['password']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi mật khẩu mới hợp lệ truyền vào change_password_after_reset | không có phân hoạch lỗi tại unit này (đã qua form validation) | không có biên số |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-326-BB-01` | Phân hoạch | token: P1; password: P1 | self.kwargs = {'token': 'valid-tok'}; stub change_password_after_reset -> True; stub super().form_valid -> resp | view.form_valid(form(password='NewPass123')) | Gọi change_password_after_reset('valid-tok', 'NewPass123'), gọi messages.success(request, phrases.cfp.auth_reset_success), trả về resp | Đúng như kết quả mong đợi | **Pass** |
| `V2-326-BB-02` | Phân hoạch | token: P2 (invalid); password: P1 | self.kwargs = {'token': 'bad-tok'}; stub change_password_after_reset -> False | view.form_valid(form(password='NewPass123')) | Trả về self.token_invalid(), không gọi messages.success và không gọi super().form_valid | Đúng như kết quả mong đợi | **Pass** |
| `V2-326-BB-03` | Phân hoạch | token: P2 (missing); password: P1 | self.kwargs = {}; stub change_password_after_reset -> False | view.form_valid(form(password='NewPass123')) | Gọi change_password_after_reset(None, 'NewPass123') và trả về self.token_invalid() | Đúng như kết quả mong đợi | **Pass** |
