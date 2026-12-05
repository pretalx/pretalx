# U263 · `ProfileView.profile_form` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 103–115)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U263_ProfileView_profile_form.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| is_form_bound(request,'profile') | P1: True (POST form=profile); P2: False | - | không có biên số – chỉ phân hoạch |
| can_edit_speaker | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U263-BB-01 | is_form_bound(request,'profile'): P2; can_edit_speaker: P1 | GET trang profile, CfP mở (user được sửa); flow step profile có fields [{'key':'name'}] | profile_form | SpeakerProfileForm không bound (data=None, files=None), with_email=False, read_only=False, event=request.event, instance=user.get_speaker(event), field_configuration = [{'key':'name'}] | Đúng như kết quả mong đợi | Pass |
| U263-BB-02 | is_form_bound(request,'profile'): P1; can_edit_speaker: P2 | POST form=profile, name='A'; CfP đóng, user không được sửa | profile_form | Form bound với data=request.POST, files=request.FILES; read_only=True (field name disabled) | Đúng như kết quả mong đợi | Pass |
