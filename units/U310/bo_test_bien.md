# U310 · `validate_speakers_within_limit` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/validators/speaker.py` (dòng 11–35)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U310_validate_speakers_within_limit.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U310-BB-05 | Biên | tổng: =max (P1) | max_speakers=3 | current=1, pending=1, additional=1 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U310-BB-06 | Biên | max_speakers: P1; tổng: =50 (P1) | max_speakers=None | current=1, pending=0, additional=49 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U310-BB-07 | Cận biên | tổng: max-1 (P1) | cfp.max_speakers=3 | current=1, pending=0, additional=1 | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U310-BB-08 | Cận biên | tổng: max+1 (P2) | max_speakers=3 | current=2, pending=1, additional=1 | ValidationError 'This would exceed the maximum of 3 speakers per proposal. Currently: 2 speaker(s) and 1 pending invitation(s).' | Đúng như kết quả mong đợi | Pass |
| U310-BB-09 | Cận biên | max_speakers: P1; tổng: 51 (P2) | max_speakers=None | current=1, pending=0, additional=50 | ValidationError '...maximum of 50 speakers...' | Đúng như kết quả mong đợi | Pass |
