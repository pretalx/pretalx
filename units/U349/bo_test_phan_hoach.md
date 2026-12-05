# U349 · `EventForm._init_attendee_signup_fields` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 250–268)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U349_EventForm__init_attendee_signup_fields.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| feature_flag use_tracks | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| submission_types / tracks có attendee_signup_required | P1: không có; P2: có ≥1 | - | số đối tượng required: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U349-BB-01 | feature_flag use_tracks: P2; submission_types / tracks có attendee_signup_required: P2 | feature_flags['use_tracks']=False; 2 submission type, 1 có attendee_signup_required=True (pk=5) | EventForm(instance=event) | fields['attendee_signup_types'].queryset = 2 type của event; initial['attendee_signup_types']==[5]; 'attendee_signup_tracks' không có trong fields | Đúng như kết quả mong đợi | Pass |
| U349-BB-02 | feature_flag use_tracks: P1; submission_types / tracks có attendee_signup_required: P1 | use_tracks=True; 1 type, tracks A, B đều attendee_signup_required=False | EventForm(instance=event) | fields['attendee_signup_tracks'].queryset = {A,B}; initial['attendee_signup_types']==[]; initial['attendee_signup_tracks']==[] | Đúng như kết quả mong đợi | Pass |
