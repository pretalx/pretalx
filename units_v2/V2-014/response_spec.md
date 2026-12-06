# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-014` (`RequestRequire.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/forms.py`

Dưới đây là đặc tả Input / Output của unit `RequestRequire.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-014 `RequestRequire.__init__`
`cfp/forms.py:103-158` · phương thức (khởi tạo) · V(G) 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `Meta.request_require` | self | danh sách tên trường | — |
| `visibility` của mỗi trường | cấu hình CfP (mặc định theo `default_fields`) | str | `"do_not_ask"`; `"optional"`; `"required"` |
| `min_length`, `max_length` của mỗi trường | cấu hình CfP | int hoặc rỗng | cả hai rỗng; chỉ min; chỉ max; cả hai |
| `count_length_in` | cấu hình CfP | str | `"chars"`; `"words"` |
| `tag_limits` | cấu hình CfP | cặp (min, max) | cả hai rỗng; có ít nhất một giới hạn |
| help text sẵn có của trường `tags` | self | str | rỗng; có |

**Output** (thay đổi tập trường của form)

| Điều kiện | Kết quả |
|---|---|
| `visibility` = `"do_not_ask"` | Trường bị xóa khỏi form |
| Trường không có trong form | Bỏ qua |
| `visibility` = `"required"` / `"optional"` | Trường bắt buộc / không bắt buộc |
| Có `min_length` hoặc `max_length` | Widget có thuộc tính `data-minlength`, `data-maxlength` (giới hạn nào có giá trị), `data-count-in`; trường có thêm validator kiểm tra độ dài (U203); help text được nối thêm câu giới hạn (U182) |
| Có trường `tags` và có giới hạn số thẻ | Thêm validator kiểm tra số thẻ (U183); help text = help text gốc + câu giới hạn số thẻ |
| Có trường `tags`, không có giới hạn, có help text gốc | Help text trở về giá trị gốc |

**Tùy chọn**
- Ghi chú: trường không nằm trong `default_fields()` gây `KeyError`, kể cả khi đã có trong cấu hình CfP.
