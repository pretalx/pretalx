# U191 · `create_speaker_profile` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/domain/profile.py` (dòng 21–41)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U191_create_speaker_profile.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| email | P1: chuỗi email; P2: None/'' | - | không có biên số – chỉ phân hoạch |
| name | P1: chuỗi; P2: None/'' | - | không có biên số – chỉ phân hoạch |
| tổ hợp email/name | P1: ít nhất một có giá trị | P2: cả hai rỗng → ValueError | không có biên số – chỉ phân hoạch |
| locale | P1: 'de'; P2: None/'' → lưu None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U191-BB-01 | email: P1; name: P1; tổ hợp email/name: P1; locale: P1 | event E | create_speaker_profile(E, name='Ann', email='a@x.org', locale='de', log_user=orga) | Tạo SpeakerProfile(event=E, name='Ann', email='a@x.org', locale='de', origin=ORGA, user=None); log 'pretalx.speaker.create' orga=True data {'email':'a@x.org','name':'Ann'}; trả về profile | Đúng như kết quả mong đợi | Pass |
| U191-BB-02 | email: P1; name: P2; tổ hợp email/name: P1; locale: P2 | event E | create_speaker_profile(E, email='b@x.org', name='', locale='') | profile.name None, email 'b@x.org', locale None; được tạo thành công | Đúng như kết quả mong đợi | Pass |
| U191-BB-03 | email: P2; name: P1; tổ hợp email/name: P1; locale: P1 | event E | create_speaker_profile(E, name='Bob', email='', locale='de') | profile.email None, name 'Bob', locale 'de' | Đúng như kết quả mong đợi | Pass |
| U191-BB-04 | tổ hợp email/name: P2 | - | create_speaker_profile(E, name='', email=None) | ValueError 'create_speaker_profile() requires an email or a name'; không tạo bản ghi | Đúng như kết quả mong đợi | Pass |
