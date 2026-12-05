# Kiểm thử Hộp đen hợp nhất — V2-387 (`Answer.save`)

- **File nguồn:** `src/pretalx/submission/models/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_387_Answer_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Update_fields | P1: None; P2: iterable không chứa "answer_file" (vd. ["answer"], []); P3: iterable chứa "answer_file" (vd. ["answer_file"], ("answer_file", "question")) | — |
| Self.answer_file.name | P1: chuỗi tên tệp hợp lệ (vd. "uploads/slides.pdf") | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-387-BB-01` | Phân hoạch | update_fields: P1 | self.answer="old", super().save được stub | save(update_fields=None) | self.answer giữ nguyên "old", gọi super().save(update_fields=None) và trả về kết quả của super().save | Đúng như kết quả mong đợi | **Pass** |
| `V2-387-BB-02` | Phân hoạch | update_fields: P2 | self.answer="old", super().save được stub | save(update_fields=["question"]) | self.answer giữ nguyên "old", gọi super().save(update_fields=["question"]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-387-BB-03` | Phân hoạch | update_fields: P3; self.answer_file.name: P1 | self.answer="old", self.answer_file.name="uploads/slides.pdf", super().save được stub | save(update_fields=["answer_file"]) | self.answer == "file://uploads/slides.pdf", gọi super().save(update_fields={"answer_file", "answer"}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-387-BB-04` | Phân hoạch | update_fields: P3 (nhiều trường); self.answer_file.name: P1 | self.answer_file.name="a.txt", super().save được stub | save("arg1", update_fields=("answer_file", "question"), force_update=True) | self.answer == "file://a.txt", gọi super().save("arg1", update_fields={"answer_file", "question", "answer"}, force_update=True) | Đúng như kết quả mong đợi | **Pass** |
