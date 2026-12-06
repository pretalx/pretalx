# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-311` (`can_view_speaker_names`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/rules.py`

Dưới đây là đặc tả Input / Output của unit `can_view_speaker_names` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-311 `can_view_speaker_names`
`orga/rules.py:7-18` · hàm (predicate) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| nhóm review của người dùng trong sự kiện | DB | list `Team` | rỗng; mọi nhóm ép ẩn tên diễn giả; có nhóm không ép |
| giai đoạn review đang bật | DB | `ReviewPhase` hoặc rỗng | không có; cho xem tên; không cho xem tên |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có nhóm review và mọi nhóm đều ép ẩn tên | `False` |
| Có giai đoạn review đang bật cho phép xem tên | `True` |
| Còn lại | `False` |
