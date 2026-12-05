# U126 · `SpeakerSerializer.get_answers` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/api/serializers/speaker.py` (dòng 67–79)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U126_SpeakerSerializer_get_answers.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U126-BB-05 | Biên | questions: P2 / 0 | context không có 'questions' | obj=speaker có answer a1 | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U126-BB-06 | Biên | answers: P3 / 0 | questions=[qA SPEAKER]; speaker không có answer | obj=speaker | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U126-BB-07 | Cận biên | questions: 1; answers: 1 | questions=[qA SPEAKER pos=1]; speaker có aA | obj=speaker | Trả về [aA.pk] | Đúng như kết quả mong đợi | Pass |
