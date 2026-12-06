# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-109` (`get_event_access_user`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/mixins.py`

Dưới đây là đặc tả Input / Output của unit `get_event_access_user` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-109 `get_event_access_user`
`common/views/mixins.py:121-150` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.event_access_user` | thuộc tính `request` | User \| None \| không có | đã cache (`User` hoặc `None`) hoặc chưa đặt (mặc định `UNRESOLVED_EVENT_ACCESS`) |
| `request.user.is_authenticated` | thuộc tính `request` | bool | `True`, `False` |
| `request.is_orga_url` | thuộc tính `request` | bool | `True`, `False` (hoặc không có) |
| `request.resolver_match.view_name` | thuộc tính `request` | str \| None | thuộc `EVENT_ACCESS_VIEWS` hoặc không thuộc |
| `request.session.get(f"pretalx_event_access_{request.event.pk}")` | thuộc tính `request` | str \| None | khóa session cha hợp lệ hoặc `None`/rỗng |
| Trạng thái phiên cha (`SessionStore`, `get_user`, `assert_session_not_expired`) | phụ thuộc | User / Exception | trả về user đã xác thực, user chưa xác thực, hoặc ném ngoại lệ (hết hạn / lỗi load) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.event_access_user` đã được cache (khác `UNRESOLVED_EVENT_ACCESS`) | Trả về ngay giá trị đã cache (kể cả `None`) |
| Chưa cache, thỏa cả 4 điều kiện (user chưa đăng nhập, không phải orga URL, `view_name in EVENT_ACCESS_VIEWS`, có `parent_session_key`), phiên cha hợp lệ và user phiên cha `is_authenticated=True` | Gán `request.event_access_user = user` và trả về `user` |
| Một trong 4 điều kiện sai, hoặc phiên cha lỗi/hết hạn, hoặc user phiên cha không `is_authenticated` | Gán `request.event_access_user = None` và trả về `None` |
