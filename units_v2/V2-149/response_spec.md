# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-149` (`log_settings_changes`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/log.py`

Dưới đây là đặc tả Input / Output của unit `log_settings_changes` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-149 `log_settings_changes`
`common/log.py:178-190` · hàm (`@contextmanager`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số | đối tượng model | có `pk`, `custom_css`, `__class__.objects.get(pk=...)`, `log_action(...)` |
| `action` | tham số | `str` | tên hành động ghi log |
| `person` | tham số keyword | đối tượng `User` | người thực hiện thay đổi |
| `forms` | tham số keyword | `tuple` | các form bổ sung truyền vào `settings_snapshot(obj, *forms)` (mặc định `()`) |
| `force` | tham số keyword | `bool` | `False` (mặc định) / `True` (ép ghi log nếu lần đầu trả về falsy) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trước `yield` | Tải `old_obj = obj.__class__.objects.get(pk=obj.pk)` và chụp `old_data = settings_snapshot(old_obj, *forms)` |
| Sau `yield` | Chụp `new_data = settings_snapshot(obj, *forms)` |
| `old_data.get("custom_css") != new_data.get("custom_css")` | Thay `old_data["custom_css"]` và `new_data["custom_css"]` bằng `custom_css_text(old_obj.custom_css)` và `custom_css_text(obj.custom_css)` |
| `old_data.get("custom_css") == new_data.get("custom_css")` | Không gọi `custom_css_text` |
| Sau khi xử lý `custom_css` | Gọi `log = obj.log_action(action, person=person, orga=True, old_data=old_data, new_data=new_data)` |
| `force=True` và `not log` | Gọi thêm `obj.log_action(action, person=person, orga=True)` |
| `force=False` hoặc `log` truthy | Không gọi `obj.log_action` lần thứ hai |
