# Bộ kiểm thử Hộp đen hợp nhất — V2-323 (`AdminUserVerificationView.post`)

- **File nguồn:** `src/pretalx/orga/views/admin.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_323_AdminUserVerificationView_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `kwargs['code']`, `request.POST.get('state')`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `kwargs['code']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: mã user tồn tại → get_object_or_404 trả về user | P2: mã user không tồn tại → Http404 | không có biên số – chỉ phân hoạch |
| `request.POST.get('state')` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: EmailVerificationState.VERIFIED → cập nhật + messages.success; P2: EmailVerificationState.UNVERIFIED → cập nhật + messages.success | P3: giá trị khác (ví dụ 'invalid', '', None) → không cập nhật + messages.error | không có biên số (Enum) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-323-BB-01` | Phân hoạch | kwargs['code']: P1; state: P1 | user = User(code='ABC123') tồn tại | post(request(POST={'state': VERIFIED}), code='ABC123') | Gọi set_verification_state(user, VERIFIED, actor=request.user), gọi messages.success, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-02` | Phân hoạch | kwargs['code']: P1; state: P2 | user = User(code='ABC123') tồn tại | post(request(POST={'state': UNVERIFIED}), code='ABC123') | Gọi set_verification_state(user, UNVERIFIED, actor=request.user), gọi messages.success, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-03` | Phân hoạch | kwargs['code']: P1; state: P3 ('invalid') | user = User(code='ABC123') tồn tại | post(request(POST={'state': 'invalid'}), code='ABC123') | Không gọi set_verification_state, gọi messages.error, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-04` | Phân hoạch | kwargs['code']: P1; state: P3 (None) | user = User(code='ABC123') tồn tại | post(request(POST={}), code='ABC123') | Không gọi set_verification_state, gọi messages.error, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-05` | Phân hoạch | kwargs['code']: P2 | get_object_or_404 phát sinh Http404 | post(request(POST={'state': VERIFIED}), code='MISSING') | Phát sinh Http404, không gọi set_verification_state | Đúng như kết quả mong đợi | **Pass** |
