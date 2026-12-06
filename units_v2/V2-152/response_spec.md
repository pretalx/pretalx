# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-152` (`StaleTolerantGenericForeignKeyDescriptor.__get__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/models/fields.py`

Dưới đây là đặc tả Input / Output của unit `StaleTolerantGenericForeignKeyDescriptor.__get__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-152 `StaleTolerantGenericForeignKeyDescriptor.__get__`
`common/models/fields.py:44-54` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | đối tượng model hoặc `None` | `None` (truy cập qua lớp); có |
| loại nội dung đích | DB | — | model đích đã bị gỡ (không còn); còn |
| chế độ nạp của `instance` | self | — | `FETCH_RAISE`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Model đích đã bị gỡ | Cache của trường đặt `None`; trả `None` |
| Chế độ nạp `FETCH_RAISE` | Tạm chuyển sang `FETCH_ONE` để đọc, trả đối tượng đích; sau đó (kể cả lỗi) khôi phục `FETCH_RAISE` |
| Còn lại (kể cả `instance` = `None`) | Kết quả đọc thông thường |
