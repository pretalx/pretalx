# V2-122 · `adopt_profile_picture` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 149–158)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_122_adopt_profile_picture.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `profile.profile_picture` | P1: `None` (falsy) → thoát sớm; P2: ảnh có `user_id is None` → gán `picture.user = user` và lưu; P3: ảnh có `user_id` khác `None` → giữ nguyên chủ ảnh | — | không có biên số – chỉ phân hoạch |
| `user.profile_picture_id` | P1: `None` / falsy → gán `user.profile_picture = picture` và lưu; P2: khác `None` / truthy → không ghi đè ảnh đại diện của user | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-122-BB-01 | profile.profile_picture: P1; user.profile_picture_id: P1 | `profile.profile_picture = None` | `adopt_profile_picture(profile, user)` | Trả về `None`, không gọi `user.save()` | Đúng như kết quả mong đợi | Pass |
| V2-122-BB-02 | profile.profile_picture: P2; user.profile_picture_id: P1 | `picture.user_id = None`, `user.profile_picture_id = None` | `adopt_profile_picture(profile, user)` | Gán `picture.user = user`, gọi `picture.save(update_fields=["user"])`; gán `user.profile_picture = picture`, gọi `user.save(update_fields=["profile_picture"])` | Đúng như kết quả mong đợi | Pass |
| V2-122-BB-03 | profile.profile_picture: P2; user.profile_picture_id: P2 | `picture.user_id = None`, `user.profile_picture_id = 99` | `adopt_profile_picture(profile, user)` | Gán `picture.user = user`, gọi `picture.save(update_fields=["user"])`; không gọi `user.save()` | Đúng như kết quả mong đợi | Pass |
| V2-122-BB-04 | profile.profile_picture: P3; user.profile_picture_id: P1 | `picture.user_id = 7`, `user.profile_picture_id = None` | `adopt_profile_picture(profile, user)` | Không gọi `picture.save()`; gán `user.profile_picture = picture`, gọi `user.save(update_fields=["profile_picture"])` | Đúng như kết quả mong đợi | Pass |
| V2-122-BB-05 | profile.profile_picture: P3; user.profile_picture_id: P2 | `picture.user_id = 7`, `user.profile_picture_id = 99` | `adopt_profile_picture(profile, user)` | Không gọi `picture.save()` và không gọi `user.save()` | Đúng như kết quả mong đợi | Pass |
