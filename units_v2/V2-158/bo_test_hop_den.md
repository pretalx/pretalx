# Bộ kiểm thử Hộp đen hợp nhất — V2-158 (`QuestionColumn.render`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_158_QuestionColumn_render.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `table.get_answer_for_question(record, self.question.id)`, `table.context`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `table.get_answer_for_question(record, self.question.id)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: None / falsy → trả về self.placeholder; P2: đối tượng câu trả lời truthy → gán table.context['answer'] và gọi super().render | Không có | không có biên số – chỉ phân hoạch |
| `table.context` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không có thuộc tính context → tạo Context(); P2: table.context is None → tạo Context(); P3: Context có sẵn → tái sử dụng | Không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-158-BB-01` | Phân hoạch | answer: P1 (None) | get_answer_for_question trả về None, placeholder='-' | col.render(record, table, None, bound_col) | Trả về '-', không gọi super().render | Đúng như kết quả mong đợi | **Pass** |
| `V2-158-BB-02` | Phân hoạch | answer: P2; table.context: P1 (không có thuộc tính) | table không có .context, answer='Yes' | col.render(record, table, None, bound_col) | Tạo Context() chứa answer='Yes', trả về kết quả super().render | Đúng như kết quả mong đợi | **Pass** |
| `V2-158-BB-03` | Phân hoạch | answer: P2; table.context: P2 (None) | table.context = None, answer='Yes' | col.render(record, table, None, bound_col) | Tạo Context() chứa answer='Yes', trả về kết quả super().render | Đúng như kết quả mong đợi | **Pass** |
| `V2-158-BB-04` | Phân hoạch | answer: P2; table.context: P3 (Context có sẵn) | table.context = Context({'existing': 1}), answer='Yes' | col.render(record, table, None, bound_col) | Giữ nguyên Context cũ, thêm answer='Yes', trả về kết quả super().render | Đúng như kết quả mong đợi | **Pass** |
