# U214 · `QuestionView.order_handler` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 261–277)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U214_QuestionView_order_handler.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| has_update_permission | P1: True | P2: False -> permission_denied | không có biên số – chỉ phân hoạch |
| GET target | P1: 'sessions' hoặc 'speakers' | P2: 'reviews', '', None, giá trị lạ -> Http404 | không có biên số – chỉ phân hoạch |
| POST order | P1: chuỗi id số phân tách dấu phẩy; P2: rỗng/thiếu -> chỉ trả list | P3: chứa phần tử không phải số (kể cả rỗng do dấu phẩy thừa) | số phần tử: 0 (''), 1, nhiều |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U214-BB-01 | has_update_permission: P1; GET target: P1; POST order: P1 | orga có quyền; câu hỏi pk 5,3,9 target submission | POST ?target=sessions, order='9,5,3' | reorder_questions gọi với target=QuestionTarget.SUBMISSION, ordered_positions=[(0,9),(1,5),(2,3)], person=user; trả về self.list(...) 200 | Đúng như kết quả mong đợi | Pass |
| U214-BB-02 | POST order: P2 | orga có quyền | POST ?target=speakers, không có trường order | Không gọi reorder_questions; trả về list (200) | Đúng như kết quả mong đợi | Pass |
| U214-BB-03 | has_update_permission: P2 | user chỉ xem | POST ?target=sessions, order='1,2' | Gọi permission_denied, raise Http404 (user đã đăng nhập); không reorder | Đúng như kết quả mong đợi | Pass |
| U214-BB-04 | GET target: P2 | orga có quyền | POST ?target=reviews | Http404 | Đúng như kết quả mong đợi | Pass |
| U214-BB-05 | POST order: P3 | orga có quyền | POST ?target=sessions, order='1,a,3' | HttpResponseBadRequest 400 'Invalid order parameter'; không reorder | Đúng như kết quả mong đợi | Pass |
