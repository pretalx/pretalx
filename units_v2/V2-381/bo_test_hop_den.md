# Bộ kiểm thử Hộp đen hợp nhất — V2-381 (`replace_question_options`)

- **File nguồn:** `src/pretalx/submission/domain/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_381_replace_question_options.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `options_data` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `options_data`: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `question`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `question` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đối tượng câu hỏi có options.all().delete() và options.create(...) hợp lệ | - | Không có biên số – chỉ phân hoạch |
| `options_data` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng []; P2: danh sách có >= 1 dict hợp lệ (answer, tùy chọn position, identifier) | P3: None (không thể duyệt -> TypeError) | độ dài `options_data`: 0 (biên dưới), 1 (cận biên), 2 (nhiều phần tử) |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-381-BB-01` | Phân hoạch | question: P1; options_data: P1 | transaction.atomic được stub | replace_question_options(question=q, options_data=[]) | Gọi q.options.all().delete(), không gọi q.options.create, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-02` | Phân hoạch | question: P1; options_data: P2 | transaction.atomic được stub | replace_question_options(question=q, options_data=[{"answer": "Yes", "position": 0}, {"answer": "No", "position": 1, "identifier": "no"}]) | Xóa cũ trước, sau đó gọi q.options.create 2 lần đúng tham số theo thứ tự, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-03` | Phân hoạch | question: P1; options_data: P3 | transaction.atomic được stub | replace_question_options(question=q, options_data=None) | Ném TypeError | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-04` | Biên | len(options_data) = 0 (biên dưới vòng lặp) | transaction.atomic được stub | options_data=[] | Gọi delete() 1 lần, create() 0 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-05` | Cận biên | len(options_data) = 1 (min + 1) | transaction.atomic được stub | options_data=[{"answer": "A"}] | Gọi delete() 1 lần, create(answer="A") 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-381-BB-06` | Cận biên | len(options_data) = 2 (min + 2) | transaction.atomic được stub | options_data=[{"answer": "A"}, {"answer": "B"}] | Gọi delete() 1 lần, create 2 lần theo đúng thứ tự "A", "B" | Đúng như kết quả mong đợi | **Pass** |
