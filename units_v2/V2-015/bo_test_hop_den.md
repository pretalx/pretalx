# Kiểm thử Hộp đen hợp nhất — V2-015 (`AnswerCreateSerializer.validate`)

- **File nguồn:** `src/pretalx/api/serializers/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_015_AnswerCreateSerializer_validate.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng lựa chọn (`options`) | Số lượng phần tử (bước nhảy 1) | 3 lựa chọn | 0 (không hợp lệ; không thể < 0), 1 (biên dưới hợp lệ), 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Biến thể câu hỏi (`question.variant`), Trường đích bắt buộc theo loại câu hỏi, Các trường đích khác loại câu hỏi.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Biến thể câu hỏi (`question.variant`) | P1: `QuestionVariant.CHOICES`; P2: `QuestionVariant.MULTIPLE`; P3: biến thể khác (vd `QuestionVariant.STRING`) | — |
| Danh sách lựa chọn (`options`) | P1: danh sách không rỗng với mọi `option.question_id == question.pk` | P2: rỗng hoặc `None` → `ValidationError`; P3: chứa option có `option.question_id != question.pk` → `ValidationError` |
| Trường đích bắt buộc theo loại câu hỏi | P1: có giá trị (truthy) | P2: thiếu hoặc `None` → `ValidationError` |
| Các trường đích khác loại câu hỏi | P1: tất cả đều rỗng hoặc `None` | P2: có ít nhất 1 trường đích khác được thiết lập → `ValidationError` |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-015-BB-01` | Phân hoạch | question.variant: P3; trường đích bắt buộc: P1; trường đích khác: P1 | Question(pk=1, variant=STRING, target=SUBMISSION) | data={'question': q, 'submission': sub} | Trả về data (qua super().validate(data)) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-02` | Phân hoạch | question.variant: P1; options: P1; trường đích bắt buộc: P1; trường đích khác: P1 | Question(pk=1, variant=CHOICES, target=SPEAKER); Option(pk=10, question_id=1) | data={'question': q, 'options': [opt1], 'speaker': spk} | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-03` | Phân hoạch | question.variant: P2; options: P1; trường đích bắt buộc: P1; trường đích khác: P1 | Question(pk=2, variant=MULTIPLE, target=REVIEWER); Option(pk=20, question_id=2), Option(pk=21, question_id=2) | data={'question': q, 'options': [opt1, opt2], 'review': rev} | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-04` | Phân hoạch | question.variant: P1; options: P2 | Question(pk=1, variant=CHOICES, target=SUBMISSION) | data={'question': q, 'options': [], 'submission': sub} | ValidationError({'options': 'This field is required for choice or multiple-choice question.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-05` | Phân hoạch | question.variant: P2; options: P3 | Question(pk=1, variant=MULTIPLE, target=SUBMISSION); Option(pk=99, question_id=2) | data={'question': q, 'options': [opt_wrong], 'submission': sub} | ValidationError({'options': 'Option 99 does not belong to question 1.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-06` | Phân hoạch | question.variant: P3; trường đích bắt buộc: P2 | Question(pk=1, variant=STRING, target=SUBMISSION) | data={'question': q} | ValidationError({'submission': 'This field is required for submission questions.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-07` | Phân hoạch | question.variant: P3; trường đích bắt buộc: P1; trường đích khác: P2 | Question(pk=1, variant=STRING, target=SUBMISSION) | data={'question': q, 'submission': sub, 'speaker': spk} | ValidationError({'person': 'Cannot set person for submission question.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-08` | Cận biên | số lượng options = 0 (min-1, không hợp lệ) | Question(pk=1, variant=CHOICES, target=SUBMISSION) | data={'question': q, 'options': [], 'submission': sub} | ValidationError({'options': 'This field is required for choice or multiple-choice question.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-09` | Biên | số lượng options = 1 (min, hợp lệ) | Question(pk=1, variant=CHOICES, target=SUBMISSION); Option(pk=10, question_id=1) | data={'question': q, 'options': [opt1], 'submission': sub} | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-10` | Cận biên | số lượng options = 2 (min+1, hợp lệ) | Question(pk=1, variant=MULTIPLE, target=SUBMISSION); Option(pk=10, question_id=1), Option(pk=11, question_id=1) | data={'question': q, 'options': [opt1, opt2], 'submission': sub} | Trả về data | Đúng như kết quả mong đợi | **Pass** |
