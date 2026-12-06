# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-204` (`ExporterView.get`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/views/schedule.py`

Dưới đây là đặc tả Input / Output của unit `ExporterView.get` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-204 `ExporterView.get`
`agenda/views/schedule.py:98-104` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.exporter` | thuộc tính `self` | `str \| None` | tên exporter đặt sẵn hoặc `None`/`""` |
| `kwargs["name"]` | tham số `**kwargs` | `str` | tên exporter fallback khi `self.exporter` falsy |
| `self.schedule` | thuộc tính `self` | `Schedule \| None` | lịch đặt sẵn hoặc `None` |
| `request.event.wip_schedule` | tham số `request` | `Schedule` | lịch WIP fallback khi `self.schedule` falsy |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `get_schedule_exporter_content(request, name, schedule)` trả về `response` hợp lệ (truthy) | Trả về `response` |
| `get_schedule_exporter_content(request, name, schedule)` trả về `None` / falsy | Ném `Http404` |
| `self.exporter` falsy và `kwargs` không có khóa `"name"` | Ném `KeyError` |
