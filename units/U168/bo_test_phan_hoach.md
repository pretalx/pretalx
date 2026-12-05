# U168 · `AddSpeakerForm._resolve_speaker` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 241–257)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U168_AddSpeakerForm__resolve_speaker.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| cleaned_data['speaker'] | P1: SpeakerProfile -> trả ngay; P2: None/chuỗi email | - | không có biên số – chỉ phân hoạch |
| cleaned_data['email'] | P1: email trùng profile trong event (không phân biệt hoa thường); P2: email mới; P3: rỗng/None | - | không có biên số – chỉ phân hoạch |
| name/locale | P1: có giá trị; P2: '' -> chuyển thành None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U168-BB-01 | cleaned_data['speaker']: P1 | profile p thuộc event | cleaned_data={'speaker':p,'email':'x@y.org'} | Trả về p; created_profile False; không gọi speaker_by_email/create_speaker_profile | Đúng như kết quả mong đợi | Pass |
| U168-BB-02 | cleaned_data['speaker']: P2; cleaned_data['email']: P1 | event có profile e với email 'a@x.org' | cleaned_data={'speaker':None,'email':'A@X.org'} | Trả về e (khớp iexact); created_profile False; không tạo profile mới | Đúng như kết quả mong đợi | Pass |
| U168-BB-03 | cleaned_data['speaker']: P2; cleaned_data['email']: P2; name/locale: P1 | không có profile email 'new@x.org' trong event | cleaned_data={'speaker':None,'email':'new@x.org','name':'Ann','locale':'de'}, user=orga | Gọi create_speaker_profile(event, name='Ann', email='new@x.org', locale='de', log_user=orga); created_profile True; trả về profile mới | Đúng như kết quả mong đợi | Pass |
| U168-BB-04 | cleaned_data['email']: P3; name/locale: P2 | - | cleaned_data={'speaker':None,'email':'','name':'','locale':''} | create_speaker_profile gọi với name=None, email=None, locale=None; created_profile True | Đúng như kết quả mong đợi | Pass |
