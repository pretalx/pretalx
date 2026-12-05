# V2-362 · `finalize_registration` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/verification.py` (dòng 324–327)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_362_finalize_registration.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``user`, `invited_email` (kết quả đối khớp lời mời)`, ``event`, `orga``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `user`, `invited_email` (kết quả đối khớp lời mời) | P1: khớp lời mời (`promote_on_invitation_match` → `True`) → kết thúc sớm, không gửi mail; P2: không khớp (`False`) → gửi mail xác minh | không có | không có biên số – chỉ phân hoạch |
| `event`, `orga` | P1: mặc định (`event=None, orga=False`); P2: tường minh (`event=<obj>, orga=True`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-362-BB-01 | `user, invited_email`: P1 | `promote_on_invitation_match -> True`; `send_verification_mail` được stub | `finalize_registration(user, invited_email="inv@example.com")` | Gọi `promote_on_invitation_match(user, "inv@example.com")`; không gọi `send_verification_mail`; trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-362-BB-02 | `user, invited_email`: P2; `event, orga`: P1 | `promote_on_invitation_match -> False`; `send_verification_mail` được stub | `finalize_registration(user)` | Gọi `promote_on_invitation_match(user, None)` và `send_verification_mail(user, KIND_VERIFY, event=None, orga=False)`; trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-362-BB-03 | `user, invited_email`: P2; `event, orga`: P2 | `promote_on_invitation_match -> False`; `send_verification_mail` được stub | `finalize_registration(user, event=ev, orga=True, invited_email="other@example.com")` | Gọi `send_verification_mail(user, KIND_VERIFY, event=ev, orga=True)`; trả về `None` | Đúng như kết quả mong đợi | Pass |
