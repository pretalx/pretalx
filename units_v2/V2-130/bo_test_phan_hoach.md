# V2-130 · `UserTokenAuthentication.authenticate_credentials` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/auth.py` (dòng 26–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `key` (tra cứu trong `model.objects.active()`) | P1: khớp token đang hoạt động | P2: không tồn tại / không hoạt động (`DoesNotExist` → `AuthenticationFailed`) | không có biên số |
| `token.user` (quyền `is_any_organiser`) | P1: người dùng là organiser (`True`) | P2: không phải organiser (`False` → `AuthenticationFailed`) | không có biên số |
| `token.last_used` (so với `timestamp - 1 phút`) | P1: `None` (chưa từng dùng → cập nhật & lưu); P2: `< timestamp - 1 phút` (cũ hơn 1 phút → cập nhật & lưu); P3: `>= timestamp - 1 phút` (trong vòng 1 phút → không lưu) | Không áp dụng | `timestamp - 60 giây` (bước ±1 giây: `11:58:59`, `11:59:00`, `11:59:01` với `now = 12:00:00`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-130-BB-01 | `key`: P2 (Invalid) | `model.objects.active()...get` ném `model.DoesNotExist` | `auth.authenticate_credentials("missing-key")` | Ném `AuthenticationFailed("Invalid token.")` | Đúng như kết quả mong đợi | Pass |
| V2-130-BB-02 | `key`: P1; `token.user`: P2 (Invalid) | Token active tồn tại, `is_any_organiser` trả về `False` | `auth.authenticate_credentials("non-orga-key")` | Ném `AuthenticationFailed("Invalid token.")` | Đúng như kết quả mong đợi | Pass |
| V2-130-BB-03 | `key`: P1; `token.user`: P1; `token.last_used`: P1 (`None`) | Token active, organiser, `last_used=None`, `now=2025-01-15 12:00:00` | `auth.authenticate_credentials("valid-key")` | Trả về `(token.user, token)`; `token.last_used == now`; gọi `token.save(update_fields=["last_used"])` | Đúng như kết quả mong đợi | Pass |
| V2-130-BB-04 | `key`: P1; `token.user`: P1; `token.last_used`: P2 (`< now - 1p`) | Token active, organiser, `last_used=2025-01-15 11:50:00`, `now=2025-01-15 12:00:00` | `auth.authenticate_credentials("valid-key")` | Trả về `(token.user, token)`; `token.last_used == now`; gọi `token.save(update_fields=["last_used"])` | Đúng như kết quả mong đợi | Pass |
| V2-130-BB-05 | `key`: P1; `token.user`: P1; `token.last_used`: P3 (`>= now - 1p`) | Token active, organiser, `last_used=2025-01-15 11:59:30`, `now=2025-01-15 12:00:00` | `auth.authenticate_credentials("valid-key")` | Trả về `(token.user, token)`; giữ nguyên `last_used`; KHÔNG gọi `token.save()` | Đúng như kết quả mong đợi | Pass |
