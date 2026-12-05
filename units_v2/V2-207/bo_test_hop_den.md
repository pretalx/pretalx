# Kiểm thử Hộp đen hợp nhất — V2-207 (`FeedbackView.form_valid`)

- **File nguồn:** `src/pretalx/agenda/views/talk.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_207_FeedbackView_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.can_give_feedback | P1: True (được phép gửi phản hồi); P2: False (không được phép gửi phản hồi) | không có |
| Form | P1: đối tượng form hợp lệ có .save() | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-207-BB-01` | Phân hoạch | can_give_feedback: P1; form: P1 | stub FormView.form_valid, messages.success; self.can_give_feedback = True | view.form_valid(form) | Gọi super().form_valid(form), form.save(), messages.success(request, phrases.agenda.feedback_success), trả về result | Đúng như kết quả mong đợi | **Pass** |
| `V2-207-BB-02` | Phân hoạch | can_give_feedback: P2; form: P1 | stub FormView.form_invalid, messages.success; self.can_give_feedback = False | view.form_valid(form) | Gọi super().form_invalid(form) và trả về kết quả đó; không gọi form.save() hay messages.success | Đúng như kết quả mong đợi | **Pass** |
