# U305 · `submission_state_facets` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 196–215)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U305_submission_state_facets.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U305-BB-03 | Biên | usable_states: 0 phần tử (P1) | như trên | usable_states=[] | Giống None (không lọc): {'submitted':2,'rejected':1,'pending_state__accepted':1} | Đúng như kết quả mong đợi | Pass |
| U305-BB-04 | Cận biên | usable_states: 1 phần tử (P2) | như trên | usable_states=['rejected'] | Trả về {'rejected':1}; không có key pending_state__* | Đúng như kết quả mong đợi | Pass |
