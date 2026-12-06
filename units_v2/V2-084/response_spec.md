# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-084` (`CfPEditorMixin.get_step_context`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/cfp.py`

Dưới đây là đặc tả Input / Output của unit `CfPEditorMixin.get_step_context` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-084 `CfPEditorMixin.get_step_context`
`orga/views/cfp.py:894-930` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `step_id` | tham số | str | không tồn tại trong `self.flow.steps_dict`; bằng `CfPFlow.STEP_USER`; bằng `CfPFlow.STEP_QUESTIONS`; hoặc `step_id` hợp lệ khác (vd `"info"`) |
| `self.flow.steps_dict`, `self.flow.get_step_config(step_id)` | thuộc tính `self` | dict / method | `step` tương ứng (có `label`, tùy chọn `_title`, `_text`); `step_config` (có hoặc không có khóa `"title"`, `"text"`) |
| `self._get_questions_by_target`, `self._get_step_fields`, `self._get_available_fields` | phương thức `self` | callable | trả về danh sách câu hỏi active/inactive hoặc danh sách trường của bước |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `step_id` không có trong `self.flow.steps_dict` (hoặc falsy) | Trả về `{"error": "Step not found", "step_id": step_id}` |
| `step_id == CfPFlow.STEP_USER` | Context gồm `step_id`, `step`, `step_title`, `step_text`, `is_static=True`, `fields=[]`, `available_fields=[]` |
| `step_id == CfPFlow.STEP_QUESTIONS` | Context gồm `step_id`, `step`, `step_title`, `step_text`, `is_questions=True`, `fields=[]`, `available_fields=[]`, cùng `submission_questions`, `inactive_submission_questions`, `speaker_questions`, `inactive_speaker_questions` |
| `step_id` hợp lệ khác (`case _`) | Context gồm `step_id`, `step`, `step_title`, `step_text`, `is_static=False`, `fields=self._get_step_fields(step, step_config)`, `available_fields=self._get_available_fields(step)` |
