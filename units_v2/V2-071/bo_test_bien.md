# V2-071 · `SubmissionOrgaSerializer.create` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/submission.py` (dòng 396–415)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_071_SubmissionOrgaSerializer_create.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-071-BB-04 | Biên | len(assigned_reviewers) == 0 ([] khác None) và len(tags) == 0 ([]) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'assigned_reviewers': [], 'tags': []} | Gọi assigned_reviewers.set([]); create_submission nhận tags=() | Đúng như kết quả mong đợi | Pass |
| V2-071-BB-05 | Cận biên | len(assigned_reviewers) == 1 ([r1]) và len(tags) == 1 ([t1]) | event.locale='en', request.user=u1 | validated_data={'title': 'Talk', 'assigned_reviewers': [r1], 'tags': [t1]} | Gọi assigned_reviewers.set([r1]); create_submission nhận tags=[t1] | Đúng như kết quả mong đợi | Pass |
