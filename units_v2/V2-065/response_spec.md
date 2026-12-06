# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-065` (`update_token_events`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/domain/auth_token.py`

Dưới đây là đặc tả Input / Output của unit `update_token_events` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-065 `update_token_events`
`person/domain/auth_token.py:10-33` · hàm · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `token.user.is_administrator` | tham số `token` | bool | `True`; `False` |
| `token.all_events` | tham số `token` | bool | `True`; `False` |
| `token.user.get_events_with_any_permission()` | tham số `token` | Iterable[Event] | rỗng; chứa 1 hoặc nhiều sự kiện |
| `token.limit_events` | tham số `token` | Manager | tập sự kiện giới hạn (con của `permitted`; giao một phần; không giao với `permitted`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `token.user.is_administrator == True` | Trả về `None`, không sửa `limit_events`, không đặt `expires`, không gọi `save()` |
| Không phải admin, `token.all_events == True`, user không còn quyền ở sự kiện nào | Đặt `token.expires = now()`, gọi `token.save(update_fields=["expires"])` |
| Không phải admin, `token.all_events == True`, user vẫn còn ít nhất 1 sự kiện có quyền | Không đặt `expires`, không gọi `save()` |
| Không phải admin, `token.all_events == False`, `limit_events` là tập con của `permitted` (`to_remove` rỗng) | Trả về `None`, không gọi `remove()`, không gọi `save()` |
| Không phải admin, `token.all_events == False`, có sự kiện mất quyền nhưng sau khi gỡ vẫn còn `limit_events` | Gọi `token.limit_events.remove(*to_remove)`, không đặt `expires`, không gọi `save()` |
| Không phải admin, `token.all_events == False`, sau khi gỡ không còn sự kiện nào trong `limit_events` | Gọi `token.limit_events.remove(*to_remove)`, đặt `token.expires = now()`, gọi `token.save(update_fields=["expires"])` |
