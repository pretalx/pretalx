# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-177` (`DashboardEventListView.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/dashboard.py`

Dưới đây là đặc tả Input / Output của unit `DashboardEventListView.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-177 `DashboardEventListView.get_context_data`
`orga/views/dashboard.py:78-88` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.queryset` | thuộc tính `self` | iterable các event có `.date_to: date` | rỗng `[]`; chứa sự kiện hiện tại/tương lai (`date_to >= now().date()`); chứa sự kiện quá khứ (`date_to < now().date()`); hỗn hợp |
| `self.request.user` | thuộc tính `self` | đối tượng User | người dùng đang đăng nhập, truyền vào `speaker_events_for_user` |
| `**kwargs` | tham số | `dict` | tham số chuyển tiếp tới `super().get_context_data(**kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.queryset` rỗng | `context["current_orga_events"] == []`, `context["past_orga_events"] == []`, `context["speaker_events"] == speaker_events_for_user(self.request.user)` |
| Sự kiện có `event.date_to >= now().date()` | Chèn vào đầu `context["current_orga_events"]` (`insert(0, event)` → đảo ngược thứ tự duyệt) |
| Sự kiện có `event.date_to < now().date()` | Thêm vào cuối `context["past_orga_events"]` (`append(event)` → giữ nguyên thứ tự duyệt) |
