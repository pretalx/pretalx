# V2-084 · `CfPEditorMixin.get_step_context` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 894–930)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_084_CfPEditorMixin_get_step_context.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``step_id``, ``step_config` (từ `self.flow.get_step_config(step_id)`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `step_id` | P1: `CfPFlow.STEP_USER` → bước tĩnh (`is_static=True`); P2: `CfPFlow.STEP_QUESTIONS` → bước câu hỏi (`is_questions=True` + 4 danh sách câu hỏi); P3: `step_id` hợp lệ khác (vd `"info"`) → bước động (`is_static=False`, nạp `fields` & `available_fields`) | P4: `step_id` không có trong `self.flow.steps_dict` → `{"error": "Step not found", "step_id": step_id}` | không có biên số – chỉ phân hoạch |
| `step_config` (từ `self.flow.get_step_config(step_id)`) | P1: Có khóa `"title"` và `"text"` → dùng giá trị trong config; P2: Không có khóa `"title"`/`"text"` → fallback sang `step._title`/`step.label` và `step._text`/`""` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-084-BB-01 | `step_id`: P4 (không tồn tại) | `flow.steps_dict = {}` | `CfPEditorMixin.get_step_context(view, "unknown")` | `{"error": "Step not found", "step_id": "unknown"}` | Đúng như kết quả mong đợi | Pass |
| V2-084-BB-02 | `step_id`: P1 (`STEP_USER`); `step_config`: P1 (có title/text) | `steps_dict` chứa `STEP_USER`, `step_config={"title": "Custom User", "text": "Intro"}` | `CfPEditorMixin.get_step_context(view, CfPFlow.STEP_USER)` | `step_title == "Custom User"`, `step_text == "Intro"`, `is_static is True`, `fields == []`, `available_fields == []` | Đúng như kết quả mong đợi | Pass |
| V2-084-BB-03 | `step_id`: P2 (`STEP_QUESTIONS`); `step_config`: P2 (fallback `step.label` & `""`) | `steps_dict` chứa `STEP_QUESTIONS`, `step_config={}` | `CfPEditorMixin.get_step_context(view, CfPFlow.STEP_QUESTIONS)` | `is_questions is True`, `fields == []`, `available_fields == []`, đầy đủ 4 khóa câu hỏi active/inactive cho `submission` và `speaker` | Đúng như kết quả mong đợi | Pass |
| V2-084-BB-04 | `step_id`: P3 (`"info"`); `step_config`: P2 (fallback `_title`/`_text`) | `steps_dict` chứa `"info"` có `_title="Info Title"`, `_text="Info Text"`, `step_config={}` | `CfPEditorMixin.get_step_context(view, "info")` | `step_title == "Info Title"`, `step_text == "Info Text"`, `is_static is False`, `fields` và `available_fields` lấy từ helper tương ứng | Đúng như kết quả mong đợi | Pass |
