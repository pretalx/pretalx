# V2-323 · `AdminUserVerificationView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 234–245)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_323_AdminUserVerificationView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `kwargs["code"]`, `request.POST.get("state")`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| kwargs["code"] | P1: mã user tồn tại → `get_object_or_404` trả về `user` | P2: mã user không tồn tại → `Http404` | không có biên số – chỉ phân hoạch |
| request.POST.get("state") | P1: `EmailVerificationState.VERIFIED` → cập nhật + `messages.success`; P2: `EmailVerificationState.UNVERIFIED` → cập nhật + `messages.success` | P3: giá trị khác (ví dụ `"invalid"`, `""`, `None`) → không cập nhật + `messages.error` | không có biên số (Enum) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-323-BB-01 | kwargs["code"]: P1; state: P1 | `user = User(code="ABC123")` tồn tại | `post(request(POST={"state": VERIFIED}), code="ABC123")` | Gọi `set_verification_state(user, VERIFIED, actor=request.user)`, gọi `messages.success`, redirect tới `orga:admin.user.detail` | Đúng như kết quả mong đợi | Pass |
| V2-323-BB-02 | kwargs["code"]: P1; state: P2 | `user = User(code="ABC123")` tồn tại | `post(request(POST={"state": UNVERIFIED}), code="ABC123")` | Gọi `set_verification_state(user, UNVERIFIED, actor=request.user)`, gọi `messages.success`, redirect tới `orga:admin.user.detail` | Đúng như kết quả mong đợi | Pass |
| V2-323-BB-03 | kwargs["code"]: P1; state: P3 (`"invalid"`) | `user = User(code="ABC123")` tồn tại | `post(request(POST={"state": "invalid"}), code="ABC123")` | Không gọi `set_verification_state`, gọi `messages.error`, redirect tới `orga:admin.user.detail` | Đúng như kết quả mong đợi | Pass |
| V2-323-BB-04 | kwargs["code"]: P1; state: P3 (`None`) | `user = User(code="ABC123")` tồn tại | `post(request(POST={}), code="ABC123")` | Không gọi `set_verification_state`, gọi `messages.error`, redirect tới `orga:admin.user.detail` | Đúng như kết quả mong đợi | Pass |
| V2-323-BB-05 | kwargs["code"]: P2 | `get_object_or_404` phát sinh `Http404` | `post(request(POST={"state": VERIFIED}), code="MISSING")` | Phát sinh `Http404`, không gọi `set_verification_state` | Đúng như kết quả mong đợi | Pass |
