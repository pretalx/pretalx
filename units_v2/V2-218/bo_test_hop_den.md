# Bộ kiểm thử Hộp đen hợp nhất — V2-218 (`AnswerOptionViewSet.perform_destroy`)

- **File nguồn:** `src/pretalx/api/views/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_218_AnswerOptionViewSet_perform_destroy.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `instance`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `instance` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: tùy chọn chưa dùng trong câu trả lời (instance.answers.exists() == False) | P2: tùy chọn đã dùng trong câu trả lời (instance.answers.exists() == True) → ValidationError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-218-BB-01` | Phân hoạch | instance: P1 | instance.answers.exists() trả về False; stub transaction.atomic và super().perform_destroy | view.perform_destroy(option_obj) | Mở transaction.atomic(), gọi option_obj.logged_actions().delete() rồi trả về kết quả super().perform_destroy(option_obj) | Đúng như kết quả mong đợi | **Pass** |
| `V2-218-BB-02` | Phân hoạch | instance: P2 | instance.answers.exists() trả về True; stub transaction.atomic và super().perform_destroy | view.perform_destroy(option_obj) | Ném ValidationError("You cannot delete an option object that has been used in answers."); không xóa log và không gọi super().perform_destroy | Đúng như kết quả mong đợi | **Pass** |
