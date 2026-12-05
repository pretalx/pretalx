# V2-192 · `question_answer_summary` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 211–241)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_192_question_answer_summary.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``question.answers` (sau lọc theo `talks`, `speakers`)`, ``question.variant``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``question.answers` (sau lọc theo `talks`, `speakers`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `question.variant` | P1: `QuestionVariant.CHOICES` hoặc `QuestionVariant.MULTIPLE` → nhóm theo `options`, `options__answer`; P2: `QuestionVariant.FILE` → danh sách `{"answer": a, "count": 1}`; P3: các biến thể khác (`TEXT`, `STRING`, `NUMBER`, `BOOLEAN`, ...) → nhóm theo `answer` | không có | không có biên (`Enum`) |
| `question.answers` (sau lọc theo `talks`, `speakers`) | P1: không rỗng (≥ 1 câu trả lời); P2: rỗng (0 câu trả lời) | không có | số lượng câu trả lời trong nhánh `FILE`: `0`, `1`, `2` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-192-BB-01 | `question.variant`: P1 (`CHOICES`); `answers`: P1 | `answers.count() == 3`, `count_missing_answers == 1` | `question_answer_summary(question=q_choices, talks=talks, speakers=speakers)` | Trả về `{"answer_count": 3, "missing_answers": 1, "grouped_answers": <nhóm theo options, options__answer sắp -count>}` | Đúng như kết quả mong đợi | Pass |
| V2-192-BB-02 | `question.variant`: P1 (`MULTIPLE`); `answers`: P1 | `answers.count() == 2`, `count_missing_answers == 0` | `question_answer_summary(question=q_multiple, talks=talks, speakers=speakers)` | Trả về `{"answer_count": 2, "missing_answers": 0, "grouped_answers": <nhóm theo options, options__answer sắp -count>}` | Đúng như kết quả mong đợi | Pass |
| V2-192-BB-03 | `question.variant`: P2 (`FILE`); `answers`: P1 | `answers = [a1, a2]`, `count_missing_answers == 1` | `question_answer_summary(question=q_file, talks=talks, speakers=speakers)` | Trả về `{"answer_count": 2, "missing_answers": 1, "grouped_answers": [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}]}` | Đúng như kết quả mong đợi | Pass |
| V2-192-BB-04 | `question.variant`: P2 (`FILE`); `answers`: P2 | `answers = []`, `count_missing_answers == 4` | `question_answer_summary(question=q_file, talks=talks, speakers=speakers)` | Trả về `{"answer_count": 0, "missing_answers": 4, "grouped_answers": []}` | Đúng như kết quả mong đợi | Pass |
| V2-192-BB-05 | `question.variant`: P3 (`TEXT`); `answers`: P1 | `answers.count() == 5`, `count_missing_answers == 2` | `question_answer_summary(question=q_text, talks=talks, speakers=speakers)` | Trả về `{"answer_count": 5, "missing_answers": 2, "grouped_answers": <nhóm theo answer sắp -count>}` | Đúng như kết quả mong đợi | Pass |
