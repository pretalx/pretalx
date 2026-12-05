# U368 · `RecoverView.dispatch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 126–131)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U368_RecoverView_dispatch.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| token | P1: trùng pw_reset_token của 1 user | P2: không tồn tại / None | không có biên số – chỉ phân hoạch |
| pw_reset_time | P1: >= now()-1 ngày | P2: < now()-1 ngày (hết hạn) | now-1d-1s, now-1d, now-1d+1s, now-1h (nom) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U368-BB-01 | token: P1; pw_reset_time: P1 | user u token 'abc', pw_reset_time=now-1h | GET /orga/reset/abc | self.user==u; tiếp tục super().dispatch (200 form đặt mật khẩu) | Đúng như kết quả mong đợi | Pass |
| U368-BB-02 | token: P2 | không user nào có token 'zzz' | GET /orga/reset/zzz | messages.error phrases.cfp.auth_reset_fail; redirect 302 orga:auth.reset | Đúng như kết quả mong đợi | Pass |
| U368-BB-03 | pw_reset_time: P2 | user u token 'abc', pw_reset_time=now-2 ngày | GET /orga/reset/abc | messages.error auth_reset_fail; redirect tới orga:auth.reset | Đúng như kết quả mong đợi | Pass |
