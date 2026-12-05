# V2-327 · `CfPQuestionRemind.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 594–618)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_327_CfPQuestionRemind_form_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `form.get_speakers(...)`, `form.cleaned_data["questions"]`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`form.get_speakers(...)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| form.get_speakers(...) | P1: danh sách rỗng `[]` → không gửi/tạo nháp mail; P2: có diễn giả không thiếu câu hỏi (`missing` rỗng) → bỏ qua, không tạo nháp mail; P3: có diễn giả thiếu câu hỏi (`missing` khác rỗng) → render mail và `save_draft` | không có phân hoạch không hợp lệ | số diễn giả `len(people)` (biên vòng lặp): 0, 1, 2 |
| form.cleaned_data["questions"] | P1: khác rỗng (truthy) → dùng trực tiếp, không gọi `get_question_queryset()`; P2: rỗng / `None` (falsy) → fallback sang `form.get_question_queryset()` | không có phân hoạch không hợp lệ | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-327-BB-01 | people: P1; questions: P1 | `people = []`; `cleaned_data["questions"] = [q1]` | `view.form_valid(form)` | Không gọi `missing_questions_for_speaker`, `render_template_to_mail`, `save_draft`; trả về `super().form_valid(form)` | Đúng như kết quả mong đợi | Pass |
| V2-327-BB-02 | people: P2; questions: P1 | `people = [p1]`; `missing_questions_for_speaker -> []`; `cleaned_data["questions"] = [q1]` | `view.form_valid(form)` | Không gọi `render_template_to_mail`, `save_draft`; không gọi `get_question_queryset()`; trả về `super().form_valid(form)` | Đúng như kết quả mong đợi | Pass |
| V2-327-BB-03 | people: P3; questions: P1 | `people = [p1]`; `missing_questions_for_speaker -> [q1, q2]`; `cleaned_data["questions"] = [q1, q2]` | `view.form_valid(form)` | Render mail với `data["questions"] == "- Q1\n- Q2"`, `locale=p1.effective_locale`, gọi `save_draft(mail, to_speakers=[p1])`, trả về `super().form_valid(form)` | Đúng như kết quả mong đợi | Pass |
| V2-327-BB-04 | people: P3; questions: P2 | `people = [p1]`; `cleaned_data["questions"] = []`; `form.get_question_queryset() -> [q_all]` | `view.form_valid(form)` | Gọi `form.get_question_queryset()` và truyền `[q_all]` vào `missing_questions_for_speaker`, lưu draft và trả về `super().form_valid(form)` | Đúng như kết quả mong đợi | Pass |
