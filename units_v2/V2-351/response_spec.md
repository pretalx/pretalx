# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-351` (`SubmissionDelete.action_object_name`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionDelete.action_object_name` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-351 `SubmissionDelete.action_object_name`
`orga/views/submission.py:330-334` · thuộc tính · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.use_confirm_dialog` | self | bool | True; False |
| tiêu đề bài | DB | str | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| True | Tiêu đề bài |
| False | `""` |
