# V2-207 · `FeedbackView.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/talk.py` (dòng 296–302)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_207_FeedbackView_form_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.can_give_feedback``, ``form``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.can_give_feedback` | P1: `True` (được phép gửi phản hồi); P2: `False` (không được phép gửi phản hồi) | không có | không có biên số (kiểu bool) |
| `form` | P1: đối tượng form hợp lệ có `.save()` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-207-BB-01 | can_give_feedback: P1; form: P1 | stub `FormView.form_valid`, `messages.success`; `self.can_give_feedback = True` | `view.form_valid(form)` | Gọi `super().form_valid(form)`, `form.save()`, `messages.success(request, phrases.agenda.feedback_success)`, trả về `result` | Đúng như kết quả mong đợi | Pass |
| V2-207-BB-02 | can_give_feedback: P2; form: P1 | stub `FormView.form_invalid`, `messages.success`; `self.can_give_feedback = False` | `view.form_valid(form)` | Gọi `super().form_invalid(form)` và trả về kết quả đó; không gọi `form.save()` hay `messages.success` | Đúng như kết quả mong đợi | Pass |
