# U323 · `DeleteAccountView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 635–642)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U323_DeleteAccountView_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| POST really | P1: có giá trị truthy | P2: thiếu/rỗng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U323-BB-01 | POST really: P1 | user đăng nhập | POST really=on | deactivate_user(user) gọi; logout; message 'Your account has now been deleted.'; redirect event.urls.base | Đúng như kết quả mong đợi | Pass |
| U323-BB-02 | POST really: P2 | user đăng nhập | POST không có really | message error 'Are you really sure? Please tick the box'; redirect event.urls.user + '?really'; user vẫn active | Đúng như kết quả mong đợi | Pass |
