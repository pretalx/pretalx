# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-073` (`get_image_for_model`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/image.py`

Dưới đây là đặc tả Input / Output của unit `get_image_for_model` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-073 `get_image_for_model`
`common/image.py:244-264` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `model` | tham số từ khóa | str | `"Answer"`, `"Event"`, `"Profilepicture"`, `"Submission"`; chuỗi khác không hợp lệ |
| `pk` | tham số từ khóa | int | khóa chính bản ghi tồn tại trong CSDL; khóa chính không tồn tại |
| `field` | tham số từ khóa | str | tên thuộc tính có giá trị truthy; tên thuộc tính có giá trị falsy (`""`, `None`); tên thuộc tính không tồn tại |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `model` không thuộc `{"Answer", "Event", "Profilepicture", "Submission"}` | Trả về `None` |
| `model` hợp lệ nhưng không tìm thấy bản ghi theo `pk` | Trả về `None` |
| Tìm thấy bản ghi, `getattr(instance, field, None)` có giá trị truthy | Trả về giá trị trường ảnh đó (có `select_related("event")` với `"Submission"` và `select_related("question__event", "submission", "speaker", "review")` với `"Answer"`) |
| Tìm thấy bản ghi nhưng `field` không tồn tại hoặc giá trị falsy | Trả về `None` |
