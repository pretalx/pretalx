# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-221` (`ScheduleViewSet.get_exporter`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/schedule.py`

Dưới đây là đặc tả Input / Output của unit `ScheduleViewSet.get_exporter` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-221 `ScheduleViewSet.get_exporter`
`api/views/schedule.py:225-230` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | đối tượng request HTTP hợp lệ |
| `event` | tham số | str | slug sự kiện |
| `pk` | tham số | `int \| str \| None` | khóa chính lịch (mặc định `None`) |
| `name` | tham số | `str \| None` | tên exporter (mặc định `None`) |
| `self.get_object()` & `get_schedule_exporter_content(request, name, schedule)` | trạng thái `self` / phụ thuộc | `HttpResponse \| None` | trả về `HttpResponse` hợp lệ (truthy) hoặc `None`/falsy |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `get_schedule_exporter_content(request, name, schedule)` trả về đối tượng truthy | Trả về trực tiếp `response` đó |
| `get_schedule_exporter_content(request, name, schedule)` trả về `None` / falsy | Ném `Http404` |
