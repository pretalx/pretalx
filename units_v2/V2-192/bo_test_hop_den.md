# Kiểm thử Hộp đen hợp nhất — V2-192 (`question_answer_summary`)

- **File nguồn:** `src/pretalx/submission/domain/queries/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_192_question_answer_summary.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Question.answers (sau lọc theo talks, speakers) | Số lượng phần tử (bước nhảy 1) | kích thước giữa miền hợp lệ | số lượng câu trả lời trong nhánh FILE: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Question.variant.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Question.variant | P1: QuestionVariant.CHOICES hoặc QuestionVariant.MULTIPLE → nhóm theo options, options__answer; P2: QuestionVariant.FILE → danh sách {"answer": a, "count": 1}; P3: các biến thể khác (TEXT, STRING, NUMBER, BOOLEAN, ...) → nhóm theo answer | không có |
| Question.answers (sau lọc theo talks, speakers) | P1: không rỗng (≥ 1 câu trả lời); P2: rỗng (0 câu trả lời) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-192-BB-01` | Phân hoạch | question.variant: P1 (CHOICES); answers: P1 | answers.count() == 3, count_missing_answers == 1 | question_answer_summary(question=q_choices, talks=talks, speakers=speakers) | Trả về {"answer_count": 3, "missing_answers": 1, "grouped_answers": <nhóm theo options, options__answer sắp -count>} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-02` | Phân hoạch | question.variant: P1 (MULTIPLE); answers: P1 | answers.count() == 2, count_missing_answers == 0 | question_answer_summary(question=q_multiple, talks=talks, speakers=speakers) | Trả về {"answer_count": 2, "missing_answers": 0, "grouped_answers": <nhóm theo options, options__answer sắp -count>} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-03` | Phân hoạch | question.variant: P2 (FILE); answers: P1 | answers = [a1, a2], count_missing_answers == 1 | question_answer_summary(question=q_file, talks=talks, speakers=speakers) | Trả về {"answer_count": 2, "missing_answers": 1, "grouped_answers": [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-04` | Phân hoạch | question.variant: P2 (FILE); answers: P2 | answers = [], count_missing_answers == 4 | question_answer_summary(question=q_file, talks=talks, speakers=speakers) | Trả về {"answer_count": 0, "missing_answers": 4, "grouped_answers": []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-05` | Phân hoạch | question.variant: P3 (TEXT); answers: P1 | answers.count() == 5, count_missing_answers == 2 | question_answer_summary(question=q_text, talks=talks, speakers=speakers) | Trả về {"answer_count": 5, "missing_answers": 2, "grouped_answers": <nhóm theo answer sắp -count>} | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-06` | Biên | len(answers) == 0 (min, nhánh FILE) | question.variant = QuestionVariant.FILE, answers = [] | question_answer_summary(question=q, talks=t, speakers=s) | answer_count == 0, grouped_answers == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-07` | Cận biên | len(answers) == 1 (min+1, nhánh FILE) | question.variant = QuestionVariant.FILE, answers = [a1] | question_answer_summary(question=q, talks=t, speakers=s) | answer_count == 1, grouped_answers == [{"answer": a1, "count": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-192-BB-08` | Cận biên | len(answers) == 2 (vòng lặp > 1 phần tử, nhánh FILE) | question.variant = QuestionVariant.FILE, answers = [a1, a2] | question_answer_summary(question=q, talks=t, speakers=s) | answer_count == 2, grouped_answers == [{"answer": a1, "count": 1}, {"answer": a2, "count": 1}] | Đúng như kết quả mong đợi | **Pass** |
