# U219 · `SpeakerLoginInfoForm.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 185–200)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U219_SpeakerLoginInfoForm_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| thay đổi login (email changed hoặc có password mới) | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| old_password | P1: có | P2: rỗng/thiếu | không có biên số – chỉ phân hoạch |
| lỗi sẵn ở old_password | P1: chưa có; P2: đã có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U219-BB-01 | thay đổi login (email changed hoặc có password mới): P1; old_password: P1; lỗi sẵn ở old_password: P1 | user email 'a@x.org' | email='b@x.org', old_password='Correct1!' (đúng) | Không thêm lỗi từ clean (trả data) | Đúng như kết quả mong đợi | Pass |
| U219-BB-02 | thay đổi login (email changed hoặc có password mới): P1; old_password: P1; lỗi sẵn ở old_password: P2 | old_password đã có lỗi từ clean_old_password | email='b@x.org', old_password sai | Không thêm lỗi trùng; chỉ 1 lỗi ở old_password (lỗi từ clean_old_password) | Đúng như kết quả mong đợi | Pass |
| U219-BB-03 | thay đổi login (email changed hoặc có password mới): P2; old_password: P1; lỗi sẵn ở old_password: P1 | user email 'a@x.org' | email không đổi, password rỗng, old_password='Correct1!' | Không lỗi old_password | Đúng như kết quả mong đợi | Pass |
| U219-BB-04 | thay đổi login (email changed hoặc có password mới): P1; old_password: P2; lỗi sẵn ở old_password: P1 | user email 'a@x.org' | email='b@x.org', old_password='' | Lỗi field old_password code 'pw_current_required' message 'Please enter your current password to change your login data.' | Đúng như kết quả mong đợi | Pass |
| U219-BB-05 | thay đổi login (email changed hoặc có password mới): P1; old_password: P2; lỗi sẵn ở old_password: P1 | user email 'a@x.org' | email không đổi, password='NewPass123!', old_password='' | Lỗi old_password code 'pw_current_required' như trên | Đúng như kết quả mong đợi | Pass |
