# U194 · `update_review_phase` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/review.py` (dòng 94–112)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U194_update_review_phase.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U194-BB-06 | Biên | phase.end: =now (P2) | now=T; A active end=T | event | Trả về A (end>=now) | Đúng như kết quả mong đợi | Pass |
| U194-BB-07 | Biên | phase.start: =now (P2) | không phase active; B start=T end=None | event | activate B; trả về B | Đúng như kết quả mong đợi | Pass |
| U194-BB-08 | Cận biên | phase.end: now-1s (P3) | now=T; A active end=T-1s; B start=T, end=None | event | A.is_active=False lưu; B được activate (is_active=True, log '.activate'); trả về B | Đúng như kết quả mong đợi | Pass |
| U194-BB-09 | Cận biên | phase.end: now+1s (P2) | now=T; A active end=T+1s | event | Trả về A | Đúng như kết quả mong đợi | Pass |
| U194-BB-10 | Cận biên | phase.start: now+1s (P3) | không phase active; B start=T+1s | event | Không activate; trả về None | Đúng như kết quả mong đợi | Pass |
| U194-BB-11 | Cận biên | phase.start: now-1s (P2) | không phase active; B start=T-1s, end=T+1 ngày | event | activate B; trả về B | Đúng như kết quả mong đợi | Pass |
