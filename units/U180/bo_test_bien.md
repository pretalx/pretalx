# U180 · `SubmissionSerializer.get_tags` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 269–277)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U180_SubmissionSerializer_get_tags.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U180-BB-04 | Biên | tags: P3 / 0 | Submission không có tag | context={} | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U180-BB-05 | Cận biên | tags: 1 | Submission có đúng 1 tag t1 public | context={} | Trả về [t1.pk] | Đúng như kết quả mong đợi | Pass |
