# Bộ kiểm thử Hộp đen hợp nhất — V2-327 (`CfPQuestionRemind.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_327_CfPQuestionRemind_form_valid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `form.get_speakers(...)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số diễn giả `len(people)` (biên vòng lặp): 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `form.cleaned_data['questions']`, `form.cleaned_data["questions"]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `form.get_speakers(...)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng [] → không gửi/tạo nháp mail; P2: có diễn giả không thiếu câu hỏi (missing rỗng) → bỏ qua, không tạo nháp mail; P3: có diễn giả thiếu câu hỏi (missing khác rỗng) → render mail và save_draft | không có phân hoạch không hợp lệ | số diễn giả `len(people)` (biên vòng lặp): 0, 1, 2 |
| `form.cleaned_data['questions']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: khác rỗng (truthy) → dùng trực tiếp, không gọi get_question_queryset(); P2: rỗng / None (falsy) → fallback sang form.get_question_queryset() | không có phân hoạch không hợp lệ | không có biên số |
| `form.cleaned_data["questions"]` | int / số lượng phần tử | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-327-BB-01` | Phân hoạch | people: P1; questions: P1 | people = []; cleaned_data['questions'] = [q1] | view.form_valid(form) | Không gọi missing_questions_for_speaker, render_template_to_mail, save_draft; trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-02` | Phân hoạch | people: P2; questions: P1 | people = [p1]; missing_questions_for_speaker -> []; cleaned_data['questions'] = [q1] | view.form_valid(form) | Không gọi render_template_to_mail, save_draft; không gọi get_question_queryset(); trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-03` | Phân hoạch | people: P3; questions: P1 | people = [p1]; missing_questions_for_speaker -> [q1, q2]; cleaned_data['questions'] = [q1, q2] | view.form_valid(form) | Render mail với data['questions'] == '- Q1\n- Q2', locale=p1.effective_locale, gọi save_draft(mail, to_speakers=[p1]), trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-04` | Phân hoạch | people: P3; questions: P2 | people = [p1]; cleaned_data['questions'] = []; form.get_question_queryset() -> [q_all] | view.form_valid(form) | Gọi form.get_question_queryset() và truyền [q_all] vào missing_questions_for_speaker, lưu draft và trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-05` | Biên | len(people) = 0 (vòng lặp 0 lần) | people = [] | view.form_valid(form) | save_draft gọi 0 lần, trả về super().form_valid(form) | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-06` | Cận biên | len(people) = 1 (vòng lặp 1 lần) | people = [p1] đều thiếu 1 câu hỏi | view.form_valid(form) | save_draft gọi đúng 1 lần cho [p1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-327-BB-07` | Cận biên | len(people) = 2 (vòng lặp 2 lần) | people = [p1 | p2] đều thiếu câu hỏi | view.form_valid(form) | save_draft gọi đúng 2 lần (lần lượt [p1] và [p2]) | **Đúng như kết quả mong đợi** |
