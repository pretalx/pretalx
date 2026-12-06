### V2-104 `check_celery`
`common/checks.py:30-64` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `app_configs` | tham số | list \| None | `None` / `[]` (rỗng) hoặc danh sách app_configs không rỗng |
| `settings.CELERY_TASK_ALWAYS_EAGER` | cấu hình Django | bool | `True`, `False` |
| `settings.CELERY_RESULT_BACKEND` | cấu hình Django | str \| None | `None` / `""` (chưa cấu hình) hoặc chuỗi cấu hình backend |
| `app.broker_connection().channel().client.llen("celery")` | phụ thuộc broker | int / OSError | gọi thành công hoặc ném `OSError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `app_configs` không rỗng (truthy) | Trả về `[]` |
| `app_configs` rỗng/None và `CELERY_TASK_ALWAYS_EAGER=True` | Trả về `[]` |
| `CELERY_TASK_ALWAYS_EAGER=False` và `CELERY_RESULT_BACKEND` rỗng/None | Trả về `[CheckMessage(level=ERROR, id="pretalx.E001", ...)]` |
| `CELERY_RESULT_BACKEND` có giá trị và kết nối broker thành công | Trả về `[]` |
| `CELERY_RESULT_BACKEND` có giá trị và kết nối broker ném `OSError` | Trả về `[CheckMessage(level=WARNING, id="pretalx.W002", hint=str(e), ...)]` |
