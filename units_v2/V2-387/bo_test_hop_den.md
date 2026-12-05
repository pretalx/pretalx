# Bộ kiểm thử Hộp đen hợp nhất — V2-387 (`Answer.save`)

- **File nguồn:** `src/pretalx/submission/models/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_387_Answer_save.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `update_fields`, `self.answer_file.name`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `update_fields` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: None; P2: iterable không chứa "answer_file" (vd. ["answer"], []); P3: iterable chứa "answer_file" (vd. ["answer_file"], ("answer_file", "question")) | - | không có biên số – chỉ phân hoạch |
| `self.answer_file.name` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chuỗi tên tệp hợp lệ (vd. "uploads/slides.pdf") | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-387-BB-01` | Phân hoạch | update_fields: P1 | self.answer="old", super().save được stub | save(update_fields=None) | self.answer giữ nguyên "old", gọi super().save(update_fields=None) và trả về kết quả của super().save | Đúng như kết quả mong đợi | **Pass** |
| `V2-387-BB-02` | Phân hoạch | update_fields: P2 | self.answer="old", super().save được stub | save(update_fields=["question"]) | self.answer giữ nguyên "old", gọi super().save(update_fields=["question"]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-387-BB-03` | Phân hoạch | update_fields: P3; self.answer_file.name: P1 | self.answer="old", self.answer_file.name="uploads/slides.pdf", super().save được stub | save(update_fields=["answer_file"]) | self.answer == "file://uploads/slides.pdf", gọi super().save(update_fields={"answer_file", "answer"}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-387-BB-04` | Phân hoạch | update_fields: P3 (nhiều trường); self.answer_file.name: P1 | self.answer_file.name="a.txt", super().save được stub | save("arg1", update_fields=("answer_file", "question"), force_update=True) | self.answer == "file://a.txt", gọi super().save("arg1", update_fields={"answer_file", "question", "answer"}, force_update=True) | Đúng như kết quả mong đợi | **Pass** |
