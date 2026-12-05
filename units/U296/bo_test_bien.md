# U296 · `SubmissionDelete.action_text` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 337–346)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U296_SubmissionDelete_action_text.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U296-BB-04 | Biên | current_schedule: C1; số slot: N=0 (min-1) | user orga; submission ABC; schedule đã release nhưng ABC không có slot visible | view.action_text | phrases.base.delete_warning | Đúng như kết quả mong đợi | Pass |
| U296-BB-05 | Cận biên | current_schedule: C1; số slot: N=1 (min) | user orga; submission ABC; ABC có 1 slot visible trong schedule hiện tại | view.action_text | 'This session is part of the current schedule. All its schedule slots will also be deleted. You may want to set it to the "withdrawn" state instead.' | Đúng như kết quả mong đợi | Pass |
| U296-BB-06 | Cận biên | current_schedule: C1; số slot: N=2 (min+1) | user orga; submission ABC; ABC có 2 slot visible | view.action_text | Thông điệp 'This session is part of the current schedule...' như trên | Đúng như kết quả mong đợi | Pass |
