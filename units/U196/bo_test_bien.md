# U196 · `SubmissionInfoForm._configure_submission_types` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 139–156)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U196_SubmissionInfoForm__configure_submission_types.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U196-BB-03 | Biên | require_duration: P2; _submission_type_locked: P2; số type: P2; restricted_by_access_code: P1; duration required: P2 | access code gắn ST3 | form khởi tạo | Field giữ, initial=ST3, disabled=True; duration không required -> help_text thêm duration_help | Đúng như kết quả mong đợi | Pass |
| U196-BB-04 | Biên | số type: 0 (P1) | tất cả type hết hạn | form khởi tạo | queryset rỗng; field vẫn còn (len!=1) | Đúng như kết quả mong đợi | Pass |
| U196-BB-05 | Biên | số type: 1 (P2); restricted_by_access_code: P2 | 1 type mở, field required, không access code | form khởi tạo | Field 'submission_type' bị pop; default_values['submission_type']=ST1; duration help không được thêm | Đúng như kết quả mong đợi | Pass |
| U196-BB-06 | Cận biên | số type: 2 (P3); duration required: P2 | 2 type mở, duration không required | form khởi tạo | queryset 2 type; help_text duration = text cũ + ' ' + duration_help | Đúng như kết quả mong đợi | Pass |
