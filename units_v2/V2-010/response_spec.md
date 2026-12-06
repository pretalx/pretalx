# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-010` (`LogMixin.log_action`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/models/mixins.py`

Dưới đây là đặc tả Input / Output của unit `LogMixin.log_action` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-010 `LogMixin.log_action`
`common/models/mixins.py:71-120` · phương thức · V(G) 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| trạng thái đối tượng | self | — | chưa lưu; khóa chính không phải số nguyên; đã lưu với khóa số |
| `action` | tham số | str | bắt đầu `.` (có / không có `log_prefix`); tên đầy đủ |
| `data` | tham số | dict, giá trị khác, hoặc `None` | `None` / rỗng; dict (có khóa nhạy cảm, giá trị rỗng / không); không phải dict |
| `old_data`, `new_data` | tham số | dict hoặc `None` | cả hai `None`; có, không khác biệt; có khác biệt |
| `person`, `orga`, `content_object` | tham số | — | `content_object` có / không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đối tượng chưa lưu hoặc khóa không phải số | `None`, không ghi |
| `action` bắt đầu `.` và lớp không có tiền tố | `None`, không ghi |
| `action` bắt đầu `.` và có tiền tố | Tên hành động = tiền tố + `action` |
| Có dữ liệu cũ/mới nhưng không khác biệt và không có `data` | `None`, không ghi |
| Có khác biệt | `data["changes"]` = các khác biệt (đã bỏ khóa nhạy cảm) |
| `data` khác rỗng nhưng không phải dict | `TypeError` "Logged data should always be a dictionary, …" |
| Khóa nhạy cảm có giá trị khác rỗng | Giá trị thay bằng `"********"`; giá trị rỗng giữ nguyên |
| Còn lại | Tạo và trả `ActivityLog`: người thực hiện, đối tượng (`content_object` hoặc chính nó), hành động, `data` đã chuẩn hóa JSON, cờ `is_orga_action`, sự kiện |
