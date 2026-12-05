# Bộ kiểm thử Hộp đen hợp nhất — V2-015 (`AnswerCreateSerializer.validate`)

- **File nguồn:** `src/pretalx/api/serializers/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_015_AnswerCreateSerializer_validate.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `options (khi variant ∈ {CHOICES, MULTIPLE})` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: số phần tử len(options): 0 (không hợp lệ), 1 (biên dưới hợp lệ).
  - ``options` (khi `variant` ∈ `{CHOICES, MULTIPLE}`)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `len(options)`: `0` (không hợp lệ), `1` (biên dưới hợp lệ).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `question.variant`, `trường target bắt buộc (submission / speaker / review theo question.target)`, `các trường target khác question.target`, `trường target bắt buộc (`submission` / `speaker` / `review` theo `question.target`)`, `các trường target khác `question.target``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `question.variant` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: QuestionVariant.CHOICES; P2: QuestionVariant.MULTIPLE; P3: biến thể khác (vd. QuestionVariant.STRING) | — | Không có biên số – chỉ phân hoạch |
| `options (khi variant ∈ {CHOICES, MULTIPLE})` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: danh sách không rỗng, mọi option.question_id == question.pk | P2: rỗng / None → ValidationError; P3: chứa option có option.question_id != question.pk → ValidationError | số phần tử len(options): 0 (không hợp lệ), 1 (biên dưới hợp lệ) |
| `trường target bắt buộc (submission / speaker / review theo question.target)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: có giá trị (truthy) | P2: thiếu / None → ValidationError | không có biên số |
| `các trường target khác question.target` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: tất cả đều rỗng / None | P2: có ít nhất 1 trường target khác được thiết lập → ValidationError | không có biên số |
| ``options` (khi `variant` ∈ `{CHOICES, MULTIPLE}`)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số phần tử `len(options)`: `0` (không hợp lệ), `1` (biên dưới hợp lệ) |
| `trường target bắt buộc (`submission` / `speaker` / `review` theo `question.target`)` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |
| `các trường target khác `question.target`` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-015-BB-01` | Phân hoạch | question.variant: P3; target bắt buộc: P1; target khác: P1 | Question(pk=1, variant=STRING, target=SUBMISSION) | data={'question': q, 'submission': sub} | Trả về data (qua super().validate(data)) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-02` | Phân hoạch | question.variant: P1; options: P1; target bắt buộc: P1; target khác: P1 | Question(pk=1, variant=CHOICES, target=SPEAKER); Option(pk=10, question_id=1) | data={'question': q, 'options': [opt1], 'speaker': spk} | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-03` | Phân hoạch | question.variant: P2; options: P1; target bắt buộc: P1; target khác: P1 | Question(pk=2, variant=MULTIPLE, target=REVIEWER); Option(pk=20, question_id=2), Option(pk=21, question_id=2) | data={'question': q, 'options': [opt1, opt2], 'review': rev} | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-04` | Phân hoạch | question.variant: P1; options: P2 | Question(pk=1, variant=CHOICES, target=SUBMISSION) | data={'question': q, 'options': [], 'submission': sub} | ValidationError({'options': 'This field is required for choice or multiple-choice question.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-05` | Phân hoạch | question.variant: P2; options: P3 | Question(pk=1, variant=MULTIPLE, target=SUBMISSION); Option(pk=99, question_id=2) | data={'question': q, 'options': [opt_wrong], 'submission': sub} | ValidationError({'options': 'Option 99 does not belong to question 1.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-06` | Phân hoạch | question.variant: P3; target bắt buộc: P2 | Question(pk=1, variant=STRING, target=SUBMISSION) | data={'question': q} | ValidationError({'submission': 'This field is required for submission questions.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-07` | Phân hoạch | question.variant: P3; target bắt buộc: P1; target khác: P2 | Question(pk=1, variant=STRING, target=SUBMISSION) | data={'question': q, 'submission': sub, 'speaker': spk} | ValidationError({'person': 'Cannot set person for submission question.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-08` | Cận biên | len(options) = 0 (min-1, không hợp lệ) | Question(pk=1, variant=CHOICES, target=SUBMISSION) | data={'question': q, 'options': [], 'submission': sub} | ValidationError({'options': 'This field is required for choice or multiple-choice question.'}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-09` | Biên | len(options) = 1 (min, hợp lệ) | Question(pk=1, variant=CHOICES, target=SUBMISSION); Option(pk=10, question_id=1) | data={'question': q, 'options': [opt1], 'submission': sub} | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-015-BB-10` | Cận biên | len(options) = 2 (min+1, hợp lệ) | Question(pk=1, variant=MULTIPLE, target=SUBMISSION); Option(pk=10, question_id=1), Option(pk=11, question_id=1) | data={'question': q, 'options': [opt1, opt2], 'submission': sub} | Trả về data | Đúng như kết quả mong đợi | **Pass** |
