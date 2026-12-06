# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-020` (`FormLoggingMixin.form_valid`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `FormLoggingMixin.form_valid` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-020 `FormLoggingMixin.form_valid`
`common/views/generic.py:134-168` · phương thức · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | form | có / không có thay đổi |
| `skip_logging` | tham số | bool | True; False |
| lớp cha có `form_valid` | self | bool | có; không (dùng `_save_form`) |
| `self.object` | self | đối tượng | rỗng; mới tạo; đã lưu; có / không có `get_instance_data`, `log_action` |
| thông báo theo hành động | self | dict | có thông báo cho hành động hiện tại / không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Form được lưu; trả kết quả lưu (lớp cha hoặc `_save_form`) |
| `skip_logging` | Không thông báo, không ghi nhật ký |
| Có thông báo cho hành động | Thêm thông báo thành công |
| Form có thay đổi và đối tượng có `log_action` | Ghi nhật ký với hành động của view |
| — Đối tượng đã lưu trước đó và có `get_instance_data` | Nhật ký kèm dữ liệu cũ (đọc lại từ DB trước khi lưu) và dữ liệu mới |
| — Đối tượng mới | Nhật ký không kèm dữ liệu cũ / mới |
| Form không thay đổi | Không ghi nhật ký |
