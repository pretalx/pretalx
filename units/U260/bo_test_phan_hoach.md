# U260 · `QuestionViewSet.icon` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/question.py` (dòng 138–146)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U260_QuestionViewSet_icon.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, request] → question.show_icon | P1: True | P2: False | không có biên số – chỉ phân hoạch |
| Input [self, request] → question.icon | P1: khóa có trong PLATFORM_ICONS ('github','bsky',...) | P2: None/''; P3: chuỗi không có trong PLATFORM_ICONS | không có biên số – chỉ phân hoạch |
| Input [self, request] → question (get_object) | P1: tồn tại và user được xem | P2: không tồn tại/không được xem | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U260-BB-01 | show_icon: P1; icon: P1; question: P1 | Question show_icon=True, icon='github', user được xem | GET /api/events/<e>/questions/<id>/icon/ | 200, Content-Type 'image/svg+xml', body = PLATFORM_ICONS['github'] | Đúng như kết quả mong đợi | Pass |
| U260-BB-02 | show_icon: P2 | show_icon=False, icon='github' | GET icon | 404, body rỗng | Đúng như kết quả mong đợi | Pass |
| U260-BB-03 | icon: P2 | show_icon=True, icon=None | GET icon | 404 | Đúng như kết quả mong đợi | Pass |
| U260-BB-04 | icon: P3 | show_icon=True, icon='myspace' | GET icon | 404 | Đúng như kết quả mong đợi | Pass |
| U260-BB-05 | question: P2 | Question id không tồn tại | GET icon id=999999 | 404 (Http404 từ get_object) | Đúng như kết quả mong đợi | Pass |
