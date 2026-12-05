# U113 · `SubmissionSerializer.get_resources` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 280–289)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U113_SubmissionSerializer_get_resources.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U113-BB-05 | Biên | số resource: 0 | Submission không resource | context={} | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U113-BB-06 | Cận biên | số resource: 1 | Submission có r1 public link='https://b.org' | context={} | Trả về [r1.pk] | Đúng như kết quả mong đợi | Pass |
