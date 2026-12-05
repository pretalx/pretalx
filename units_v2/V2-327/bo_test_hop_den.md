# Kiểm thử Hộp đen hợp nhất — V2-327 (`CfPQuestionRemind.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_327_CfPQuestionRemind_form_valid.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Form.get_speakers(...) | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | số diễn giả `len(people)` (biên vòng lặp): 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Form.cleaned_data['questions'].

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Form.get_speakers(...) | P1: danh sách rỗng [] → không gửi/tạo nháp mail; P2: có diễn giả không thiếu câu hỏi (missing rỗng) → bỏ qua, không tạo nháp mail; P3: có diễn giả thiếu câu hỏi (missing khác rỗng) → render mail và save_draft | không có phân hoạch không hợp lệ |
| Form.cleaned_data['questions'] | P1: khác rỗng (truthy) → dùng trực tiếp, không gọi get_question_queryset(); P2: rỗng / None (falsy) → fallback sang form.get_question_queryset() | không có phân hoạch không hợp lệ |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-327-BB-01` | Phân hoạch | people: P1; questions: P1 | people = []; cleaned_data['questions'] = [q1] | view.form_valid(form) | Không gọi missing_questions_for_speaker, render_template_to_mail, save_draft; trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-02` | Phân hoạch | people: P2; questions: P1 | people = [p1]; missing_questions_for_speaker -> []; cleaned_data['questions'] = [q1] | view.form_valid(form) | Không gọi render_template_to_mail, save_draft; không gọi get_question_queryset(); trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-03` | Phân hoạch | people: P3; questions: P1 | people = [p1]; missing_questions_for_speaker -> [q1, q2]; cleaned_data['questions'] = [q1, q2] | view.form_valid(form) | Render mail với data['questions'] == '- Q1\n- Q2', locale=p1.effective_locale, gọi save_draft(mail, to_speakers=[p1]), trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-04` | Phân hoạch | people: P3; questions: P2 | people = [p1]; cleaned_data['questions'] = []; form.get_question_queryset() -> [q_all] | view.form_valid(form) | Gọi form.get_question_queryset() và truyền [q_all] vào missing_questions_for_speaker, lưu draft và trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-05` | Biên | len(people) = 0 (vòng lặp 0 lần) | people = [] | view.form_valid(form) | save_draft gọi 0 lần, trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-06` | Cận biên | len(people) = 1 (vòng lặp 1 lần) | people = [p1] đều thiếu 1 câu hỏi | view.form_valid(form) | save_draft gọi đúng 1 lần cho [p1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-07` | Cận biên | len(people) = 2 (vòng lặp 2 lần) | people = [p1 | p2] đều thiếu câu hỏi | view.form_valid(form) | save_draft gọi đúng 2 lần (lần lượt [p1] và [p2]) | **Đúng như kết quả mong đợi** |
