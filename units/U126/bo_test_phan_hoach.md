# U126 · `SpeakerSerializer.get_answers` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/speaker.py` (dòng 67–79)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U126_SpeakerSerializer_get_answers.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| context['questions'] | P1: có question target SPEAKER | P2: thiếu khóa/[]; P3: chỉ question target khác (SUBMISSION/REVIEWER) | số question: 0, 1, 2 |
| obj.answers | P1: answer cho question trong danh sách; P2: answer cho question ngoài danh sách; P3: không answer |  | số answer: 0, 1, 2 |
| flex field expand 'answers' | P1: không expand (trả pk); P2: expand=answers (serialize) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U126-BB-01 | questions: P1; answers: P1; expand: P1 | qA SPEAKER position=2, qB SPEAKER position=1; context questions=[qA,qB]; speaker có aA, aB; không ?expand | obj=speaker | Trả về [aB.pk, aA.pk] (sắp theo question.position) | Đúng như kết quả mong đợi | Pass |
| U126-BB-02 | questions: P1; answers: P1; expand: P2 | questions=[qA SPEAKER]; request ?expand=answers | obj=speaker có aA | Trả về list dict serialize của aA (có 'id', 'answer', ...) | Đúng như kết quả mong đợi | Pass |
| U126-BB-03 | questions: P1; answers: P2; expand: P1 | questions=[qA SPEAKER]; speaker chỉ có aC (qC không trong questions) | obj=speaker | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U126-BB-04 | questions: P3 | questions=[q_sub target SUBMISSION]; speaker có answer cho q_sub | obj=speaker | Trả về [] | Đúng như kết quả mong đợi | Pass |
