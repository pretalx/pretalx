# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-169` (`EventForm.clean_custom_domain`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/event/interfaces/forms/event.py`

Dưới đây là đặc tả Input / Output của unit `EventForm.clean_custom_domain` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-169 `EventForm.clean_custom_domain`
`event/interfaces/forms/event.py:277-291` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.cleaned_data["custom_domain"]` | thuộc tính `self` | `str \| None` | chuỗi domain mới hoặc rỗng/`None` |
| `self.initial.get("custom_domain")` | thuộc tính `self` | `str \| None` | domain ban đầu (trùng sau chuẩn hóa với `cleaned_data["custom_domain"]`; hoặc khác) |
| kết quả DNS (`validate_custom_domain`, `custom_domain_points_to_site`) | trạng thái phân giải DNS | `tuple` / `bool` | domain hợp lệ & trỏ tới `settings.SITE_HOST`; domain hợp lệ nhưng chưa trỏ tới site; domain rỗng sau chuẩn hóa; domain không hợp lệ (`ValidationError` từ `validate_custom_domain`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `normalize_custom_domain(cleaned_data)` bằng `normalize_custom_domain(initial)` | Trả về `value` ngay lập tức, không gọi `validate_custom_domain`, không đặt `self.custom_domain_warning` |
| Domain thay đổi, `validate_custom_domain` trả về `(value, resolution)` với `value` khác rỗng và `custom_domain_points_to_site(value, resolution)` là `False` | Gán `self.custom_domain_warning` thông báo nhắc cấu hình CNAME tới `settings.SITE_HOST` và trả về `value` |
| Domain thay đổi, `value` rỗng (`""`/`None`) hoặc `custom_domain_points_to_site(value, resolution)` là `True` | Không đặt `self.custom_domain_warning`, trả về `value` |
| Domain thay đổi và `validate_custom_domain` ném `ValidationError` | Ngoại lệ `ValidationError` được truyền ra ngoài |
