# U383 · `ProfilePictureMixin.avatar_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/picture.py` (dòng 42–50)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U383_ProfilePictureMixin_avatar_url.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| profile_picture_id | P1: có; P2: None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U383-BB-01 | profile_picture_id: P1 | user có ProfilePicture với avatar_url '/media/avatars/a.png' | user.avatar_url | Trả '/media/avatars/a.png' | Đúng như kết quả mong đợi | Pass |
| U383-BB-02 | profile_picture_id: P2 | user không ảnh (profile_picture_id None) | user.avatar_url | Trả None | Đúng như kết quả mong đợi | Pass |
