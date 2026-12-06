# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-343` (`TeamView.form_handler`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/organiser.py`

Dưới đây là đặc tả Input / Output của unit `TeamView.form_handler` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-343 `TeamView.form_handler`
`orga/views/organiser.py:150-153` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.action` | trạng thái `self` | `str \| None` | `"update"` hoặc giá trị khác (`"create"`, `"detail"`, `None`) |
| `request` | tham số | `HttpRequest` | `request.POST.get("form")` bằng `"invite"` hoặc giá trị khác / không có |
| `*args, **kwargs` | tham số | vị trí / từ khóa | các tham số bổ sung chuyển tiếp cho `super().form_handler` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.action == "update"` và `request.POST.get("form") == "invite"` | Gọi và trả về `self.invite_form_handler(request)` |
| Các trường hợp còn lại | Gọi và trả về `super().form_handler(request, *args, **kwargs)` |
