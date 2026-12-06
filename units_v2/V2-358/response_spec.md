# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-358` (`create_speaker_profile`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/domain/profile.py`

Dưới đây là đặc tả Input / Output của unit `create_speaker_profile` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-358 `create_speaker_profile`
`person/domain/profile.py:21-41` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `name` | tham số | str hoặc `None` | rỗng / `None`; có |
| `email` | tham số | str hoặc `None` | rỗng / `None`; có |
| `locale` | tham số | str hoặc `None` | rỗng / `None`; có |
| `log_user` | tham số | `User` hoặc `None` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có cả `name` lẫn `email` | `ValueError` |
| Còn lại | Hồ sơ diễn giả mới (nguồn ban tổ chức); giá trị rỗng lưu thành `None`; ghi nhật ký `pretalx.speaker.create` với email và tên hiển thị |
