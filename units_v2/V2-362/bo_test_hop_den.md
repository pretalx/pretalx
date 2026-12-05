# Bộ kiểm thử Hộp đen hợp nhất — V2-362 (`finalize_registration`)

- **File nguồn:** `src/pretalx/person/domain/verification.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_362_finalize_registration.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user, invited_email (kết quả đối khớp lời mời)`, `event, orga`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user, invited_email (kết quả đối khớp lời mời)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: khớp lời mời (promote_on_invitation_match → True) → kết thúc sớm, không gửi mail; P2: không khớp (False) → gửi mail xác minh | không có | không có biên số – chỉ phân hoạch |
| `event, orga` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: mặc định (event=None, orga=False); P2: tường minh (event=<obj>, orga=True) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-362-BB-01` | Phân hoạch | user, invited_email: P1 | promote_on_invitation_match -> True; send_verification_mail được stub | finalize_registration(user, invited_email="inv@example.com") | Gọi promote_on_invitation_match(user, "inv@example.com"); không gọi send_verification_mail; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-362-BB-02` | Phân hoạch | user, invited_email: P2; event, orga: P1 | promote_on_invitation_match -> False; send_verification_mail được stub | finalize_registration(user) | Gọi promote_on_invitation_match(user, None) và send_verification_mail(user, KIND_VERIFY, event=None, orga=False); trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-362-BB-03` | Phân hoạch | user, invited_email: P2; event, orga: P2 | promote_on_invitation_match -> False; send_verification_mail được stub | finalize_registration(user, event=ev, orga=True, invited_email="other@example.com") | Gọi send_verification_mail(user, KIND_VERIFY, event=ev, orga=True); trả về None | Đúng như kết quả mong đợi | **Pass** |
