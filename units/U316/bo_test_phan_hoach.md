# U316 · `AnswerOptionViewSet.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/question.py` (dòng 184–194)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U316_AnswerOptionViewSet_get_queryset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| questions_for_user(event,user) | P1: có question CHOICES/MULTIPLE; P2: rỗng |  | không có biên số – chỉ phân hoạch |
| question.variant | P1: CHOICES; P2: MULTIPLE | P3: biến thể khác (TEXT, ...) | không có biên số – chỉ phân hoạch |
| expand | P1: không; P2: question.tracks và/hoặc question.submission_types |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U316-BB-01 | questions: P1; variant: P1; expand: P1 | Event E có q_choice (CHOICES, 2 option); event khác có question CHOICES với option o_x; user orga | GET /answer-options/ | Queryset gồm đúng 2 option của q_choice; không chứa o_x | Đúng như kết quả mong đợi | Pass |
| U316-BB-02 | questions: P1; variant: P2; expand: P2 | Event E có q_multi (MULTIPLE, 1 option); user orga | GET /answer-options/?expand=question.tracks,question.submission_types | Queryset chứa option của q_multi; prefetch_related có 'question__tracks', 'question__submission_types' | Đúng như kết quả mong đợi | Pass |
| U316-BB-03 | questions: P2 | User không được xem question nào | GET list | Queryset rỗng | Đúng như kết quả mong đợi | Pass |
| U316-BB-04 | variant: P3 | Event có q_text (TEXT) có option rác; user orga | GET list | Không chứa option của q_text | Đúng như kết quả mong đợi | Pass |
