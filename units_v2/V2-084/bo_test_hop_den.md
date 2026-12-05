# Bộ kiểm thử Hộp đen hợp nhất — V2-084 (`CfPEditorMixin.get_step_context`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_084_CfPEditorMixin_get_step_context.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `step_id`, `step_config (từ self.flow.get_step_config(step_id))`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `step_id` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: CfPFlow.STEP_USER → bước tĩnh (is_static=True); P2: CfPFlow.STEP_QUESTIONS → bước câu hỏi (is_questions=True + 4 danh sách câu hỏi); P3: step_id hợp lệ khác (vd "info") → bước động (is_static=False, nạp fields & available_fields) | P4: step_id không có trong self.flow.steps_dict → {"error": "Step not found", "step_id": step_id} | không có biên số – chỉ phân hoạch |
| `step_config (từ self.flow.get_step_config(step_id))` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: Có khóa "title" và "text" → dùng giá trị trong config; P2: Không có khóa "title"/"text" → fallback sang step._title/step.label và step._text/"" | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-084-BB-01` | Phân hoạch | step_id: P4 (không tồn tại) | flow.steps_dict = {} | CfPEditorMixin.get_step_context(view, "unknown") | {"error": "Step not found", "step_id": "unknown"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-084-BB-02` | Phân hoạch | step_id: P1 (STEP_USER); step_config: P1 (có title/text) | steps_dict chứa STEP_USER, step_config={"title": "Custom User", "text": "Intro"} | CfPEditorMixin.get_step_context(view, CfPFlow.STEP_USER) | step_title == "Custom User", step_text == "Intro", is_static is True, fields == [], available_fields == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-084-BB-03` | Phân hoạch | step_id: P2 (STEP_QUESTIONS); step_config: P2 (fallback step.label & """") | steps_dict chứa STEP_QUESTIONS, step_config={} | CfPEditorMixin.get_step_context(view, CfPFlow.STEP_QUESTIONS) | is_questions is True, fields == [], available_fields == [], đầy đủ 4 khóa câu hỏi active/inactive cho submission và speaker | Đúng như kết quả mong đợi | **Pass** |
| `V2-084-BB-04` | Phân hoạch | step_id: P3 ("info"); step_config: P2 (fallback _title/_text) | steps_dict chứa "info" có _title="Info Title", _text="Info Text", step_config={} | CfPEditorMixin.get_step_context(view, "info") | step_title == "Info Title", step_text == "Info Text", is_static is False, fields và available_fields lấy từ helper tương ứng | Đúng như kết quả mong đợi | **Pass** |
