# U299 · `UserForm._increment_rate_limit` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 348–353)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U299_UserForm__increment_rate_limit.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| ratelimit_key | P1: có (IP public); P2: None (không request/IP private) | - | không có biên số – chỉ phân hoạch |
| cache key tồn tại | P1: có (incr); P2: chưa có (ValueError → set 1) | - | giá trị trước: 0(chưa có), 1, 10 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U299-BB-01 | ratelimit_key: P1; cache key tồn tại: P1 | request REMOTE_ADDR='8.8.8.8', cache['pretalx_login_8.8.8.8']=10 | _increment_rate_limit() | cache key == 11 | Đúng như kết quả mong đợi | Pass |
| U299-BB-02 | ratelimit_key: P2 | request có REMOTE_ADDR='10.0.0.1' (private) | _increment_rate_limit() | Không đụng cache | Đúng như kết quả mong đợi | Pass |
