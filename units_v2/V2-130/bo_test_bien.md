# V2-130 · `UserTokenAuthentication.authenticate_credentials` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/auth.py` (dòng 26–46)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_130_UserTokenAuthentication_authenticate_credentials.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-130-BB-06 | Cận biên | `token.last_used = timestamp - 61s` (`2025-01-15 11:58:59`, ngay dưới biên -1 giây) | `now = 2025-01-15 12:00:00`, token active, organiser | `auth.authenticate_credentials("k")` | Cập nhật `token.last_used = 2025-01-15 12:00:00`, gọi `token.save(update_fields=["last_used"])`, trả về `(user, token)` | Đúng như kết quả mong đợi | Pass |
| V2-130-BB-07 | Biên | `token.last_used = timestamp - 60s` (`2025-01-15 11:59:00`, đúng biên `timestamp - 1 phút`) | `now = 2025-01-15 12:00:00`, token active, organiser | `auth.authenticate_credentials("k")` | Giữ nguyên `token.last_used = 2025-01-15 11:59:00`, KHÔNG gọi `token.save()`, trả về `(user, token)` | Đúng như kết quả mong đợi | Pass |
| V2-130-BB-08 | Cận biên | `token.last_used = timestamp - 59s` (`2025-01-15 11:59:01`, ngay trên biên +1 giây) | `now = 2025-01-15 12:00:00`, token active, organiser | `auth.authenticate_credentials("k")` | Giữ nguyên `token.last_used = 2025-01-15 11:59:01`, KHÔNG gọi `token.save()`, trả về `(user, token)` | Đúng như kết quả mong đợi | Pass |
