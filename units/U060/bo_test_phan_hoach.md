# U060 · `AnswerViewSet.perform_create` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/question.py` (dòng 285–323)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U060_AnswerViewSet_perform_create.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, serializer] → question.variant | P1: CHOICES; P2: MULTIPLE; P3: FILE; P4: khác (TEXT/NUMBER/BOOLEAN...) |  | không có biên số – chỉ phân hoạch |
| Input [self, serializer] → options | P1: rỗng/None; P2: 1 phần tử; P3: nhiều phần tử |  | số option: 0, 1, 2 |
| answer_file / answer (FILE) | P1: có answer_file; P2: không file, có answer |  | không có biên số – chỉ phân hoạch |
| Input [self, serializer] → target (submission ¦ speaker ¦ review) | P1: submission; P2: speaker; P3: review |  | không có biên số – chỉ phân hoạch |
| Input [self, serializer] → existing answer | P1: không có; P2: có, giá trị giống; P3: có, giá trị khác; P4: có, answer_string rỗng |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U060-BB-01 | variant: P4; options: P1; target: P1; existing: P1 | Question TEXT, submission S, chưa có answer; user orga | validated_data={'question': q, 'submission': S, 'answer': 'Hello'} | save_answer(value='Hello', target_object=S, existing=None); serializer.instance=answer; S.log_action('.update', orga=True, old_data=None, new_data={'question-<q.pk>': 'Hello'}) | Đúng như kết quả mong đợi | Pass |
| U060-BB-02 | variant: P2; options: P3; target: P2; existing: P3 | Question MULTIPLE target SPEAKER; SP đã có answer với answer_string 'o1' | validated_data={'question': q, 'speaker': SP, 'options': [o1,o2]} | save_answer(value=[o1,o2], target_object=SP, existing=answer cũ); log_action trên log_parent của speaker với old_data={'question-<pk>':'o1'}, new_data={'question-<pk>': answer_string mới} | Đúng như kết quả mong đợi | Pass |
| U060-BB-03 | variant: P1; options: P2; target: P3; existing: P2 | Question CHOICES target REVIEWER; review R đã có answer chọn o1 | validated_data={'question': q, 'review': R, 'options': [o1]} | save_answer(value=o1, target_object=R, existing=answer cũ); answer_string không đổi → KHÔNG gọi log_action | Đúng như kết quả mong đợi | Pass |
| U060-BB-04 | variant: P3; file: P1; target: P1; existing: P4 | Question FILE; S đã có answer với answer_string='' | answer_file=File('a.pdf'), answer='x' | save_answer value=answer_file; log_action với old_data=None, new_data={'question-<pk>': answer_string mới} | Đúng như kết quả mong đợi | Pass |
| U060-BB-05 | variant: P3; file: P2; target: P1; existing: P1 | Question FILE, chưa có answer | answer_file=None, answer='x' | save_answer value='x' | Đúng như kết quả mong đợi | Pass |
