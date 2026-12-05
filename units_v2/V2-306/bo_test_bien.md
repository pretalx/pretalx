# V2-306 · `WriteSessionMailForm.speaker_only_recipients` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 142–147)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-306-BB-06 | Biên | `len(speakers) = 0` (biên rỗng) | `cleaned_data={"speakers": [], "submissions": []}`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
| V2-306-BB-07 | Cận biên | `len(speakers) = 1`, `len(submissions) = 0` | `cleaned_data={"speakers": ["s1"], "submissions": []}`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-306-BB-08 | Cận biên | `len(speakers) = 1`, `len(submissions) = 1` | `cleaned_data={"speakers": ["s1"], "submissions": ["sub1"]}`, `has_filters=False` | `form.speaker_only_recipients` | Trả về `False` | Đúng như kết quả mong đợi | Pass |
