# U368 · `RecoverView.dispatch` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 126–131)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U368_RecoverView_dispatch.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U368-BB-04 | Biên | time: now-1d | mock now cố định; pw_reset_time = now-1 ngày đúng | GET /orga/reset/abc | Hợp lệ (gte): 200, self.user==u | Đúng như kết quả mong đợi | Pass |
| U368-BB-05 | Cận biên | time: now-1d+1s | pw_reset_time = now-1d+1s | GET /orga/reset/abc | Hợp lệ: 200 | Đúng như kết quả mong đợi | Pass |
| U368-BB-06 | Cận biên | time: now-1d-1s | pw_reset_time = now-1d-1s | GET /orga/reset/abc | messages.error phrases.cfp.auth_reset_fail; redirect tới orga:auth.reset | Đúng như kết quả mong đợi | Pass |
