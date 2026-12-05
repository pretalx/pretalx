# V2-015 · `AnswerCreateSerializer.validate` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 355–388)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_015_AnswerCreateSerializer_validate.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``options` (khi `variant` ∈ `{CHOICES, MULTIPLE}`)`, ``question.variant``, `trường target bắt buộc (`submission` / `speaker` / `review` theo `question.target`)`, `các trường target khác `question.target``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``options` (khi `variant` ∈ `{CHOICES, MULTIPLE}`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `question.variant` | P1: `QuestionVariant.CHOICES`; P2: `QuestionVariant.MULTIPLE`; P3: biến thể khác (vd. `QuestionVariant.STRING`) | — | không có biên số (Enum) |
| `options` (khi `variant` ∈ `{CHOICES, MULTIPLE}`) | P1: danh sách không rỗng, mọi `option.question_id == question.pk` | P2: rỗng / `None` → `ValidationError`; P3: chứa option có `option.question_id != question.pk` → `ValidationError` | số phần tử `len(options)`: `0` (không hợp lệ), `1` (biên dưới hợp lệ) |
| trường target bắt buộc (`submission` / `speaker` / `review` theo `question.target`) | P1: có giá trị (truthy) | P2: thiếu / `None` → `ValidationError` | không có biên số |
| các trường target khác `question.target` | P1: tất cả đều rỗng / `None` | P2: có ít nhất 1 trường target khác được thiết lập → `ValidationError` | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-015-BB-01 | `question.variant`: P3; target bắt buộc: P1; target khác: P1 | Question(pk=1, variant=STRING, target=SUBMISSION) | `data={"question": q, "submission": sub}` | Trả về `data` (qua `super().validate(data)`) | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-02 | `question.variant`: P1; `options`: P1; target bắt buộc: P1; target khác: P1 | Question(pk=1, variant=CHOICES, target=SPEAKER); Option(pk=10, question_id=1) | `data={"question": q, "options": [opt1], "speaker": spk}` | Trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-03 | `question.variant`: P2; `options`: P1; target bắt buộc: P1; target khác: P1 | Question(pk=2, variant=MULTIPLE, target=REVIEWER); Option(pk=20, question_id=2), Option(pk=21, question_id=2) | `data={"question": q, "options": [opt1, opt2], "review": rev}` | Trả về `data` | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-04 | `question.variant`: P1; `options`: P2 | Question(pk=1, variant=CHOICES, target=SUBMISSION) | `data={"question": q, "options": [], "submission": sub}` | `ValidationError({"options": "This field is required for choice or multiple-choice question."})` | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-05 | `question.variant`: P2; `options`: P3 | Question(pk=1, variant=MULTIPLE, target=SUBMISSION); Option(pk=99, question_id=2) | `data={"question": q, "options": [opt_wrong], "submission": sub}` | `ValidationError({"options": "Option 99 does not belong to question 1."})` | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-06 | `question.variant`: P3; target bắt buộc: P2 | Question(pk=1, variant=STRING, target=SUBMISSION) | `data={"question": q}` | `ValidationError({"submission": "This field is required for submission questions."})` | Đúng như kết quả mong đợi | Pass |
| V2-015-BB-07 | `question.variant`: P3; target bắt buộc: P1; target khác: P2 | Question(pk=1, variant=STRING, target=SUBMISSION) | `data={"question": q, "submission": sub, "speaker": spk}` | `ValidationError({"person": "Cannot set person for submission question."})` | Đúng như kết quả mong đợi | Pass |
