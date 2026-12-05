# U320 · `SpeakerViewSet.get_serializer_context` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/speaker.py` (dòng 117–130)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U320_SpeakerViewSet_get_serializer_context.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.event | P1: có | P2: None | không có biên số – chỉ phân hoạch |
| has_perm('submission.orga_list_submission', event) | P1: True (orga); P2: False (public) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U320-BB-01 | event: P1; perm: P1 | User orga | event=E | context['questions']=questions_for_user(E,user); context['submissions']=self.submissions_for_user; public_tags=False; public_resources=False | Đúng như kết quả mong đợi | Pass |
| U320-BB-02 | event: P1; perm: P2 | Anonymous, lịch public | event=E | public_tags=True; public_resources=True | Đúng như kết quả mong đợi | Pass |
| U320-BB-03 | event: P2 | Sinh tài liệu API | event=None | Trả về context cơ sở; không có khóa 'questions','submissions','public_tags','public_resources' | Đúng như kết quả mong đợi | Pass |
