# V2-158 · `QuestionColumn.render` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 514–525)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_158_QuestionColumn_render.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``table.get_answer_for_question(record, self.question.id)``, ``table.context``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `table.get_answer_for_question(record, self.question.id)` | P1: `None` / falsy (không có câu trả lời) → trả về `self.placeholder`; P2: đối tượng câu trả lời truthy → gán vào `table.context["answer"]` và gọi `super().render(...)` | Không có | không có biên số – chỉ phân hoạch |
| `table.context` | P1: không có thuộc tính `context` → tự tạo `Context()`; P2: `table.context is None` → tự tạo `Context()`; P3: `table.context` là đối tượng `Context` đã có sẵn → tái sử dụng | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-158-BB-01 | `answer`: P1 (`None`) | `table.get_answer_for_question` trả về `None`, `placeholder="-"` | `col.render(record, table, None, bound_col)` | Trả về `"-"`, không gọi `super().render` | Đúng như kết quả mong đợi | Pass |
| V2-158-BB-02 | `answer`: P2; `table.context`: P1 (không có thuộc tính `context`) | `table` không có `.context`, trả về `answer="Yes"` | `col.render(record, table, None, bound_col)` | `table.context` là `Context` chứa `answer="Yes"`, trả về kết quả `super().render` | Đúng như kết quả mong đợi | Pass |
| V2-158-BB-03 | `answer`: P2; `table.context`: P2 (`None`) | `table.context = None`, trả về `answer="Yes"` | `col.render(record, table, None, bound_col)` | `table.context` được gán `Context` mới chứa `answer="Yes"`, trả về kết quả `super().render` | Đúng như kết quả mong đợi | Pass |
| V2-158-BB-04 | `answer`: P2; `table.context`: P3 (`Context` có sẵn) | `table.context = Context({"existing": 1})`, trả về `answer="Yes"` | `col.render(record, table, None, bound_col)` | Giữ nguyên `table.context` cũ (còn `"existing": 1`) và thêm `answer="Yes"`, trả về kết quả `super().render` | Đúng như kết quả mong đợi | Pass |
