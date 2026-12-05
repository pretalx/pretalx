# Kiểm thử Hộp đen hợp nhất — V2-158 (`QuestionColumn.render`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_158_QuestionColumn_render.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Table.get_answer_for_question(record, self.question.id) | P1: None / falsy → trả về self.placeholder; P2: đối tượng câu trả lời truthy → gán table.context['answer'] và gọi super().render | Không có |
| Table.context | P1: không có thuộc tính context → tạo Context(); P2: table.context is None → tạo Context(); P3: Context có sẵn → tái sử dụng | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-158-BB-01` | Phân hoạch | answer: P1 (None) | get_answer_for_question trả về None, placeholder='-' | col.render(record, table, None, bound_col) | Trả về '-', không gọi super().render | Đúng như kết quả mong đợi | **Pass** |
| `V2-158-BB-02` | Phân hoạch | answer: P2; table.context: P1 (không có thuộc tính) | table không có .context, answer='Yes' | col.render(record, table, None, bound_col) | Tạo Context() chứa answer='Yes', trả về kết quả super().render | Đúng như kết quả mong đợi | **Pass** |
| `V2-158-BB-03` | Phân hoạch | answer: P2; table.context: P2 (None) | table.context = None, answer='Yes' | col.render(record, table, None, bound_col) | Tạo Context() chứa answer='Yes', trả về kết quả super().render | Đúng như kết quả mong đợi | **Pass** |
| `V2-158-BB-04` | Phân hoạch | answer: P2; table.context: P3 (Context có sẵn) | table.context = Context({'existing': 1}), answer='Yes' | col.render(record, table, None, bound_col) | Giữ nguyên Context cũ, thêm answer='Yes', trả về kết quả super().render | Đúng như kết quả mong đợi | **Pass** |
