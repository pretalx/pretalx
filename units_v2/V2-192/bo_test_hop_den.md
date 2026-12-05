# Bộ kiểm thử Hộp đen hợp nhất — V2-192 (`question_answer_summary`)

- **File nguồn:** `src/pretalx/submission/domain/queries/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_192_question_answer_summary.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `question.answers (sau lọc theo talks, speakers)` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: số lượng câu trả lời trong nhánh FILE: 0, 1, 2.
  - ``question.answers` (sau lọc theo `talks`, `speakers`)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng câu trả lời trong nhánh `FILE`: `0`, `1`, `2`.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `question.variant`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `question.variant` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: QuestionVariant.CHOICES hoặc QuestionVariant.MULTIPLE → nhóm theo options, options__answer; P2: QuestionVariant.FILE → danh sách {"answer": a, "count": 1}; P3: các biến thể khác (TEXT, STRING, NUMBER, BOOLEAN, ...) → nhóm theo answer | không có | Không có biên số – chỉ phân hoạch |
| `question.answers (sau lọc theo talks, speakers)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không rỗng (≥ 1 câu trả lời); P2: rỗng (0 câu trả lời) | không có | số lượng câu trả lời trong nhánh FILE: 0, 1, 2 |
| ``question.answers` (sau lọc theo `talks`, `speakers`)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số lượng câu trả lời trong nhánh `FILE`: `0`, `1`, `2` |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-192-BB-01` | Phân hoạch | question.variant: P1 (CHOICES); answers: P1 | answers.count() == 3, count_missing_answers == 1 | question_answer_summary(question=q_choices, talks=talks, speakers=speakers) | Trả về {"answer_count": 3, "missing_answers": 1, "grouped_answers": <nhóm theo options, options__answer sắp -count>} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-02` | Phân hoạch | question.variant: P1 (MULTIPLE); answers: P1 | answers.count() == 2, count_missing_answers == 0 | question_answer_summary(question=q_multiple, talks=talks, speakers=speakers) | Trả về {"answer_count": 2, "missing_answers": 0, "grouped_answers": <nhóm theo options, options__answer sắp -count>} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-03` | Phân hoạch | question.variant: P2 (FILE); answers: P1 | answers = [a1, a2], count_missing_answers == 1 | question_answer_summary(question=q_file, talks=talks, speakers=speakers) | Trả về {"answer_count": 2, "missing_answers": 1, "grouped_answers": [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-04` | Phân hoạch | question.variant: P2 (FILE); answers: P2 | answers = [], count_missing_answers == 4 | question_answer_summary(question=q_file, talks=talks, speakers=speakers) | Trả về {"answer_count": 0, "missing_answers": 4, "grouped_answers": []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-05` | Phân hoạch | question.variant: P3 (TEXT); answers: P1 | answers.count() == 5, count_missing_answers == 2 | question_answer_summary(question=q_text, talks=talks, speakers=speakers) | Trả về {"answer_count": 5, "missing_answers": 2, "grouped_answers": <nhóm theo answer sắp -count>} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-06` | Biên | len(answers) == 0 (min, nhánh FILE) | question.variant = QuestionVariant.FILE, answers = [] | question_answer_summary(question=q, talks=t, speakers=s) | answer_count == 0, grouped_answers == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-07` | Cận biên | len(answers) == 1 (min+1, nhánh FILE) | question.variant = QuestionVariant.FILE, answers = [a1] | question_answer_summary(question=q, talks=t, speakers=s) | answer_count == 1, grouped_answers == [{"answer": a1, "count": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-08` | Cận biên | len(answers) == 2 (vòng lặp > 1 phần tử, nhánh FILE) | question.variant = QuestionVariant.FILE, answers = [a1, a2] | question_answer_summary(question=q, talks=t, speakers=s) | answer_count == 2, grouped_answers == [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}] | Đúng như kết quả mong đợi | **Pass** |
