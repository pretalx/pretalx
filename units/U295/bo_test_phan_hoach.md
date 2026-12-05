# U295 · `SpeakerCreate.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 81–91)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U295_SpeakerCreate_form_valid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| form.has_speaker_data | H1: True; H2: False (không nhập email/tên) | - | không có biên số – chỉ phân hoạch |
| form.create_speaker(...) | C1: thành công | C2: ném SendMailException | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U295-BB-01 | has_speaker_data: H2 | user orga quyền submission.orga_update_submission; event E | POST form trống (không email, không tên) | 302 redirect tới E.orga_urls.speakers; không tạo SpeakerProfile | Đúng như kết quả mong đợi | Pass |
| U295-BB-02 | has_speaker_data: H1; create_speaker: C1 | user orga quyền submission.orga_update_submission; event E | POST email='new@x.com', name='New' | Tạo SpeakerProfile cho E; message success 'The speaker has been created.'; 302 tới speaker.orga_urls.base | Đúng như kết quả mong đợi | Pass |
| U295-BB-03 | has_speaker_data: H1; create_speaker: C2 | user orga quyền submission.orga_update_submission; event E; mock create_speaker ném SendMailException('Mail failed') | POST email='new@x.com', name='New' | form có non-field error 'Mail failed'; 200 form_invalid; transaction rollback (không có SpeakerProfile mới) | Đúng như kết quả mong đợi | Pass |
