# V2-387 · `Answer.save` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/question.py` (dòng 519–523)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_387_Answer_save.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``update_fields``, ``self.answer_file.name``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `update_fields` | P1: `None`; P2: iterable không chứa `"answer_file"` (vd. `["answer"]`, `[]`); P3: iterable chứa `"answer_file"` (vd. `["answer_file"]`, `("answer_file", "question")`) | | không có biên số – chỉ phân hoạch |
| `self.answer_file.name` | P1: chuỗi tên tệp hợp lệ (vd. `"uploads/slides.pdf"`) | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-387-BB-01 | `update_fields`: P1 | `self.answer="old"`, `super().save` được stub | `save(update_fields=None)` | `self.answer` giữ nguyên `"old"`, gọi `super().save(update_fields=None)` và trả về kết quả của `super().save` | Đúng như kết quả mong đợi | Pass |
| V2-387-BB-02 | `update_fields`: P2 | `self.answer="old"`, `super().save` được stub | `save(update_fields=["question"])` | `self.answer` giữ nguyên `"old"`, gọi `super().save(update_fields=["question"])` | Đúng như kết quả mong đợi | Pass |
| V2-387-BB-03 | `update_fields`: P3; `self.answer_file.name`: P1 | `self.answer="old"`, `self.answer_file.name="uploads/slides.pdf"`, `super().save` được stub | `save(update_fields=["answer_file"])` | `self.answer == "file://uploads/slides.pdf"`, gọi `super().save(update_fields={"answer_file", "answer"})` | Đúng như kết quả mong đợi | Pass |
| V2-387-BB-04 | `update_fields`: P3 (nhiều trường); `self.answer_file.name`: P1 | `self.answer_file.name="a.txt"`, `super().save` được stub | `save("arg1", update_fields=("answer_file", "question"), force_update=True)` | `self.answer == "file://a.txt"`, gọi `super().save("arg1", update_fields={"answer_file", "question", "answer"}, force_update=True)` | Đúng như kết quả mong đợi | Pass |
