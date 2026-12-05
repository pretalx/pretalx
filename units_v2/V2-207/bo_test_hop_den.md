# Bộ kiểm thử Hộp đen hợp nhất — V2-207 (`FeedbackView.form_valid`)

- **File nguồn:** `src/pretalx/agenda/views/talk.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_207_FeedbackView_form_valid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.can_give_feedback`, `form`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.can_give_feedback` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (được phép gửi phản hồi); P2: False (không được phép gửi phản hồi) | không có | không có biên số (kiểu bool) |
| `form` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng form hợp lệ có .save() | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-207-BB-01` | Phân hoạch | can_give_feedback: P1; form: P1 | stub FormView.form_valid, messages.success; self.can_give_feedback = True | view.form_valid(form) | Gọi super().form_valid(form), form.save(), messages.success(request, phrases.agenda.feedback_success), trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-207-BB-02` | Phân hoạch | can_give_feedback: P2; form: P1 | stub FormView.form_invalid, messages.success; self.can_give_feedback = False | view.form_valid(form) | Gọi super().form_invalid(form) và trả về kết quả đó; không gọi form.save() hay messages.success | Đúng như kết quả mong đợi | **Pass** |
