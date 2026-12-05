# U112 · `AnswerSerializer.validate` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 274–297)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U112_AnswerSerializer_validate.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U112-BB-08 | Biên | options: P1 / min (count=2) | Question MULTIPLE min_options=2, max_options=4, có option o1..o5 | options=[o1,o2] | Trả về data | Đúng như kết quả mong đợi | Pass |
| U112-BB-09 | Biên | options: P1 / max (count=4) | như trên | options=[o1,o2,o3,o4] | Trả về data | Đúng như kết quả mong đợi | Pass |
| U112-BB-10 | Biên | options: P2 / count=0 | MULTIPLE min_options=None, max_options=None | options=[] | Trả về data (không kiểm tra số lượng) | Đúng như kết quả mong đợi | Pass |
| U112-BB-11 | Cận biên | options: P3 / min-1 (count=1) | Question MULTIPLE min_options=2, max_options=4, có option o1..o5 | options=[o1] | ValidationError {'options': [... 'You selected 1 options.']} | Đúng như kết quả mong đợi | Pass |
| U112-BB-12 | Cận biên | options: P4 / max+1 (count=5) | như trên | options=[o1,o2,o3,o4,o5] | ValidationError {'options': [... 'You selected 5 options.']} | Đúng như kết quả mong đợi | Pass |
