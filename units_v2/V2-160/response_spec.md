# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-160` (`filters_to_querydict`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/export.py`

Dưới đây là đặc tả Input / Output của unit `filters_to_querydict` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-160 `filters_to_querydict`
`common/tables/export.py:366-373` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `filters` | tham số | dict hoặc `None` | `None`; `{}`; giá trị là list / tuple; giá trị đơn |

**Output**: `QueryDict` sửa được

| Điều kiện | Kết quả |
|---|---|
| `None` hoặc rỗng | `QueryDict` rỗng |
| Giá trị là list / tuple | Khóa có nhiều giá trị, mỗi giá trị là chuỗi |
| Giá trị đơn | Khóa có một giá trị chuỗi |
