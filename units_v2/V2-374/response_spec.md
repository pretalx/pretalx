# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-374` (`apply_signup_capacity_defaults`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/domain/release.py`

Dưới đây là đặc tả Input / Output của unit `apply_signup_capacity_defaults` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-374 `apply_signup_capacity_defaults`
`schedule/domain/release.py:118-142` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | Schedule | đối tượng lịch trình có `schedule.event.get_feature_flag("attendee_signup")`; hoặc `None` |
| `schedule.event.get_feature_flag("attendee_signup")` | thuộc tính/cờ của `schedule.event` | bool | `False` (tính năng tắt); `True` (tính năng bật) |
| `user` | tham số (mặc định `None`) | User \| None | `None`; đối tượng `user` hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `schedule.event.get_feature_flag("attendee_signup")` là `False` | Trả về `None` ngay, không truy vấn `Submission` và không gọi `apply_signup_capacity_changes` |
| `schedule.event.get_feature_flag("attendee_signup")` là `True` | Truy vấn các `Submission` đã xếp lịch trong `schedule`, chưa có `attendee_signup_capacity`, có phòng có `capacity` và yêu cầu signup (`_annotated_requires_signup=True`), tạo `updates = [(sub, sub.room_capacity), ...]` rồi gọi `apply_signup_capacity_changes(schedule.event, updates, user=user)` |
| `schedule is None` | Ném `AttributeError` |
