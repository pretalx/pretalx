# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-150` (`default_activitylog_display`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/log.py`

Dưới đây là đặc tả Input / Output của unit `default_activitylog_display` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-150 `default_activitylog_display`
`common/log.py:474-484` · hàm (`@receiver(activitylog_display)`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sender` | tham số | `Event` \| bất kỳ | không sử dụng trong thân hàm |
| `activitylog.action_type` | tham số | `str` | thuộc `TEMPLATE_LOG_NAMES`; thuộc `LOG_ALIASES` (ánh xạ sang `LOG_NAMES`); thuộc `LOG_NAMES` trực tiếp; không thuộc bảng nào |
| `activitylog.data` | tham số | `dict \| None \| bất kỳ` | `dict` chứa đủ mọi placeholder của mẫu; `dict` thiếu ít nhất 1 placeholder; không phải `dict` (`None`, `list`, `str`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `action_type` có trong `TEMPLATE_LOG_NAMES` và `activitylog.data` là `dict` chứa đủ mọi placeholder | Trả về chuỗi mẫu đã `format(**activitylog.data)` |
| `action_type` có trong `TEMPLATE_LOG_NAMES` nhưng `data` không phải `dict` hoặc thiếu placeholder | Bỏ qua mẫu, tra cứu tiếp `LOG_ALIASES` → `LOG_NAMES.get(action_type)` (hoặc `None`) |
| `action_type` không có trong `TEMPLATE_LOG_NAMES`, có trong `LOG_ALIASES` | Ánh xạ sang tên chuẩn và trả về `LOG_NAMES.get(mapped_action_type)` |
| `action_type` có trực tiếp trong `LOG_NAMES` | Trả về `LOG_NAMES[action_type]` |
| `action_type` không tồn tại trong các bảng trên | Trả về `None` |
