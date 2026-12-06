# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-387` (`Answer.save`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/models/question.py`

Dưới đây là đặc tả Input / Output của unit `Answer.save` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-387 `Answer.save`
`submission/models/question.py:519-523` · phương thức · V(G) = 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `update_fields` | tham số | `Iterable[str] \| None` | `None`; tập trường không chứa `"answer_file"`; tập trường có chứa `"answer_file"` |
| `self.answer_file.name` | thuộc tính `self` | `str` | tên/đường dẫn tệp hợp lệ (được đọc khi `update_fields` chứa `"answer_file"`) |
| `*args, **kwargs` | tham số | `tuple, dict` | các tham số chuyển tiếp tới `super().save(...)` |

**Output**: giá trị trả về từ `super().save(*args, update_fields=update_fields, **kwargs)`

| Điều kiện | Kết quả |
|---|---|
| `update_fields` khác `None` và chứa `"answer_file"` | Gán `self.answer = "file://" + self.answer_file.name`, bổ sung `"answer"` vào `update_fields` (dạng `set`), gọi và trả về `super().save(...)` |
| `update_fields` là `None` hoặc không chứa `"answer_file"` | Không thay đổi `self.answer` và `update_fields`, gọi và trả về `super().save(...)` |
