# U379 · `SpeakerInvite.get_object` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/speaker.py` (dòng 276–280)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U379_SpeakerInvite_get_object.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → speaker theo kwargs['code'] | C1: tồn tại trong speakers_for_user (không phân biệt hoa thường) | C2: không tồn tại | không có biên số – chỉ phân hoạch |
| Input [self] → speaker.user_id | U1: None (chưa có tài khoản) → trả speaker | U2: có user → Http404 | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U379-BB-01 | speaker theo code: C1; speaker.user_id: U1 | user orga quyền person.update_speakerprofile; event E; speaker S code 'ABCD' | kwargs code='abcd' | Trả về S (code__iexact) | Đúng như kết quả mong đợi | Pass |
| U379-BB-02 | speaker.user_id: U2 | user orga quyền person.update_speakerprofile; event E; speaker S2 code 'EFGH' có user | kwargs code='EFGH' | raise Http404 (trang invite trả 404) | Đúng như kết quả mong đợi | Pass |
| U379-BB-03 | speaker theo code: C2 | user orga quyền person.update_speakerprofile; event E | kwargs code='ZZZZ' | raise Http404 từ get_object_or_404 | Đúng như kết quả mong đợi | Pass |
