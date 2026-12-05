# U258 · `AnswerCreateSerializer.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 338–353)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U258_AnswerCreateSerializer___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| context['request'] | P1: request có event | P2: không có request; P3: request không có event | không có biên số – chỉ phân hoạch |
| request.user (quyền xem question) | P1: orga (thấy mọi question); P2: user hạn chế |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U258-BB-01 | request: P1; user: P1 | Event E có question q1, submission s1, review r1, option o1; event khác có q2 | context={'request': req(event=E, user=orga)} | question.queryset = questions_for_user(E, orga) chứa q1 không chứa q2; submission.queryset = E.submissions; review.queryset = E.reviews; options child queryset lọc question__event=E | Đúng như kết quả mong đợi | Pass |
| U258-BB-02 | request: P1; user: P2 | User chỉ thấy question public của E | context={'request': req(event=E, user hạn chế)} | question.queryset chỉ gồm question mà user được xem | Đúng như kết quả mong đợi | Pass |
| U258-BB-03 | request: P2 | Không context | AnswerCreateSerializer() | Không lỗi; queryset các field giữ mặc định (none()) | Đúng như kết quả mong đợi | Pass |
| U258-BB-04 | request: P3 | request.event=None | context={'request': req} | Return sớm; queryset không bị thay | Đúng như kết quả mong đợi | Pass |
