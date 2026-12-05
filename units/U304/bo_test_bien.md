# U304 · `redeem_access_code` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/access_code.py` (dòng 24–36)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U304_redeem_access_code.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U304-BB-05 | Biên | redeemed: max (P2) | maximum_uses=5, redeemed=5 | access_code | Raise SubmissionError('This access code can no longer be used.'); redeemed vẫn 5 | Đúng như kết quả mong đợi | Pass |
| U304-BB-06 | Biên | maximum_uses: P1 (=0) | maximum_uses=0, redeemed=0 | access_code | maximum_uses=0 coi là không giới hạn -> thành công; redeemed=1 | Đúng như kết quả mong đợi | Pass |
| U304-BB-07 | Cận biên | redeemed: max-1 (P1) | maximum_uses=5, redeemed=4 | access_code | Thành công; redeemed=5 | Đúng như kết quả mong đợi | Pass |
| U304-BB-08 | Cận biên | redeemed: max+1 (P2) | maximum_uses=5, redeemed=6 (dữ liệu lệch) | access_code | Raise SubmissionError; redeemed vẫn 6 | Đúng như kết quả mong đợi | Pass |
