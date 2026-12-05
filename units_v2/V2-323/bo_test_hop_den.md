# Kiểm thử Hộp đen hợp nhất — V2-323 (`AdminUserVerificationView.post`)

- **File nguồn:** `src/pretalx/orga/views/admin.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_323_AdminUserVerificationView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số bổ sung['code'] | P1: mã user tồn tại → get_object_or_404 trả về user | P2: mã user không tồn tại → Http404 |
| Request.POST.get('state') | P1: EmailVerificationState.VERIFIED → cập nhật + messages.success; P2: EmailVerificationState.UNVERIFIED → cập nhật + messages.success | P3: giá trị khác (ví dụ 'invalid', '', None) → không cập nhật + messages.error |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-323-BB-01` | Phân hoạch | kwargs['code']: P1; state: P1 | user = User(code='ABC123') tồn tại | post(request(POST={'state': VERIFIED}), code='ABC123') | Gọi set_verification_state(user, VERIFIED, actor=request.user), gọi messages.success, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-02` | Phân hoạch | kwargs['code']: P1; state: P2 | user = User(code='ABC123') tồn tại | post(request(POST={'state': UNVERIFIED}), code='ABC123') | Gọi set_verification_state(user, UNVERIFIED, actor=request.user), gọi messages.success, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-03` | Phân hoạch | kwargs['code']: P1; state: P3 ('invalid') | user = User(code='ABC123') tồn tại | post(request(POST={'state': 'invalid'}), code='ABC123') | Không gọi set_verification_state, gọi messages.error, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-04` | Phân hoạch | kwargs['code']: P1; state: P3 (None) | user = User(code='ABC123') tồn tại | post(request(POST={}), code='ABC123') | Không gọi set_verification_state, gọi messages.error, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-05` | Phân hoạch | kwargs['code']: P2 | get_object_or_404 phát sinh Http404 | post(request(POST={'state': VERIFIED}), code='MISSING') | Phát sinh Http404, không gọi set_verification_state | Đúng như kết quả mong đợi | **Pass** |
