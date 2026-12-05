# U083 · `available_submission_types_for_submitter` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 685–724)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U083_available_submission_types_for_submitter.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U083-BB-09 | Biên | cfp.deadline: =now (P2) | now=T; cfp.deadline=T; ST1 deadline=None; ST2 deadline=T-1s | access_code=None | CfP coi là mở: loại type có deadline<now -> ([ST1], False) | Đúng như kết quả mong đợi | Pass |
| U083-BB-10 | Biên | type.deadline: =now (P2) | cfp đóng (T-1 ngày); ST2 deadline=T | access_code=None | ST2 được giữ (deadline__gte now) -> ([ST2], False) | Đúng như kết quả mong đợi | Pass |
| U083-BB-11 | Cận biên | cfp.deadline: now-1s (P3) | now=T; cfp.deadline=T-1s; ST1 deadline=None; ST2 deadline=T+1 ngày | access_code=None | CfP đóng: chỉ type có deadline>=now -> ([ST2], False) | Đúng như kết quả mong đợi | Pass |
| U083-BB-12 | Cận biên | cfp.deadline: now+1s (P2) | now=T; cfp.deadline=T+1s; ST1 deadline=None | access_code=None | ([ST1], False) | Đúng như kết quả mong đợi | Pass |
| U083-BB-13 | Cận biên | type.deadline: now-1s (P3) | cfp mở; ST2 deadline=T-1s; ST1 không deadline | access_code=None | ST2 bị loại -> ([ST1], False) | Đúng như kết quả mong đợi | Pass |
| U083-BB-14 | Cận biên | type.deadline: now+1s (P2) | cfp mở; ST2 deadline=T+1s | access_code=None | ST2 được giữ | Đúng như kết quả mong đợi | Pass |
