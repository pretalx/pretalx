# U196 · `SubmissionInfoForm._configure_submission_types` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 139–156)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U196_SubmissionInfoForm__configure_submission_types.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cfp.require_duration | P1: True (ẩn description); P2: False | - | không có biên số – chỉ phân hoạch |
| _submission_type_locked() (instance đã lưu và state!=SUBMITTED hoặc cfp đóng) | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| số type khả dụng | P1: 0; P2: 1; P3: >=2 | - | 0, 1, 2 |
| restricted_by_access_code | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| duration field required | P1: True; P2: False (thêm duration_help) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U196-BB-01 | require_duration: P1; _submission_type_locked: P2; số type: P3; restricted_by_access_code: P2; duration required: P1 | cfp.require_duration=True (duration required); 2 type mở; không access code | form khởi tạo | submission_type.widget.description_field=None; queryset 2 type, không disabled; help_text duration không thay đổi | Đúng như kết quả mong đợi | Pass |
| U196-BB-02 | require_duration: P2; _submission_type_locked: P1 | require_duration=False; instance đã lưu state=accepted type=ST1 | form khởi tạo | queryset={ST1}; field disabled=True; return sớm, duration help không đổi | Đúng như kết quả mong đợi | Pass |
