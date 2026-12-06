# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-355` (`Anonymise.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `Anonymise.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-355 `Anonymise.get_context_data`
`orga/views/submission.py:899-911` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.next_unanonymised` | thuộc tính `self` | `Submission \| None` | `None` (không còn bài cần ẩn danh); đối tượng submission kế tiếp |
| `**kwargs` | tham số từ khóa | `dict` | rỗng hoặc chứa cặp key-value chuyển tiếp cho `super().get_context_data(**kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.next_unanonymised` falsy (`None`) | Trả về `context` từ lớp cha, với `context["submit_buttons"]` gồm 1 nút `Button(name="action", value="save")` |
| `self.next_unanonymised` truthy | Trả về `context` từ lớp cha, với `context["submit_buttons"]` gồm 2 nút: nút `save` và nút `Button(name="action", value="next", label=_("Save and go to next unanonymised"), color="secondary")` |
