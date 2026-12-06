# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-340` (`ComposeMailBaseView.handle_task_success`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/mails.py`

Dưới đây là đặc tả Input / Output của unit `ComposeMailBaseView.handle_task_success` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-340 `ComposeMailBaseView.handle_task_success`
`orga/views/mails.py:446-459` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | `HttpRequest` | yêu cầu HTTP dùng để gắn cảnh báo `messages.warning` |
| `result` | tham số | `dict` | kết quả tác vụ bất đồng bộ, có thể chứa key `"render_failures"` (`int >= 0`, mặc định `0` nếu vắng mặt) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi trường hợp | Luôn gọi `super().handle_task_success(request, result)` |
| `result.get("render_failures", 0) == 0` | Không gọi `messages.warning` |
| `result.get("render_failures", 0) == 1` | Gọi `messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.")` |
| `result.get("render_failures", 0) >= 2` | Gọi `messages.warning(request, "Could not generate {count} emails, most likely because their sessions have not been scheduled yet.")` với `{count}` được thay bằng `render_failures` |
