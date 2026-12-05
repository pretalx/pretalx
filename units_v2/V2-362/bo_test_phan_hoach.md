# V2-362 · `finalize_registration` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/verification.py` (dòng 324–327)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_362_finalize_registration.py`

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
