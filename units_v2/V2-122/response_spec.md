# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-122` (`adopt_profile_picture`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/domain/profile.py`

Dưới đây là đặc tả Input / Output của unit `adopt_profile_picture` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-122 `adopt_profile_picture`
`person/domain/profile.py:149-158` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `profile.profile_picture` | thuộc tính tham số `profile` | đối tượng ảnh \| `None` | `None` (falsy); đối tượng ảnh có `user_id is None`; đối tượng ảnh có `user_id` khác `None` |
| `user.profile_picture_id` | thuộc tính tham số `user` | `int \| None` | `None` / falsy (chưa có ảnh đại diện); giá trị khác `None` / truthy (đã có ảnh đại diện) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `profile.profile_picture` là `None` (falsy) | Trả về `None` ngay lập tức, không gọi `save()` |
| `picture` tồn tại, `picture.user_id is None` | Gán `picture.user = user` và gọi `picture.save(update_fields=["user"])` |
| `picture` tồn tại, `picture.user_id` khác `None` | Giữ nguyên `picture.user`, không gọi `picture.save()` |
| `picture` tồn tại, `not user.profile_picture_id` | Gán `user.profile_picture = picture` và gọi `user.save(update_fields=["profile_picture"])` |
| `picture` tồn tại, `user.profile_picture_id` truthy | Giữ nguyên `user.profile_picture`, không gọi `user.save()` |
