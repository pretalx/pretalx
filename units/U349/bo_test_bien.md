# U349 · `EventForm._init_attendee_signup_fields` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 250–268)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U349_EventForm__init_attendee_signup_fields.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U349-BB-03 | Biên | required: 0 | use_tracks=True; không type/track nào required | EventForm(instance=event) | initial['attendee_signup_types']==[]; initial['attendee_signup_tracks']==[] | Đúng như kết quả mong đợi | Pass |
| U349-BB-04 | Cận biên | required: 1 | use_tracks=True; tracks A(pk=7, required=True), B(required=False) | EventForm(instance=event) | fields['attendee_signup_tracks'].queryset = {A,B}; initial['attendee_signup_tracks']==[7] | Đúng như kết quả mong đợi | Pass |
