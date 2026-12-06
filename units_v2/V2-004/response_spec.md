# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-004` (`merge_speaker_profiles`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/domain/profile.py`

Dưới đây là đặc tả Input / Output của unit `merge_speaker_profiles` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-004 `merge_speaker_profiles`
`person/domain/profile.py:171-244` · hàm · V(G) 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `merged`, `survivor` | tham số | `SpeakerProfile` | — |
| `choices` | tham số | dict | mỗi trường / `picture` / `availability` / `question_<id>`: `merged`; khác; thiếu |
| ghi chú nội bộ hai hồ sơ | DB | str | rỗng / có ở mỗi bên |
| đã đến (`has_arrived`) | DB | bool | mỗi bên True / False |
| ảnh đại diện | DB | — | có / không ở mỗi bên |
| câu trả lời của `merged` | DB | list | `survivor` đã / chưa có câu trả lời cùng câu hỏi |
| vai trò diễn giả của `merged` | DB | list | bài `survivor` đã / chưa có |
| `user` | tham số | `User` hoặc `None` | — |

**Output**: `survivor` đã cập nhật; `merged` bị xóa; ghi nhật ký `pretalx.speaker.merge`

| Điều kiện | Kết quả |
|---|---|
| Trường hồ sơ chọn `merged` | Lấy giá trị của `merged` |
| `merged` có ghi chú nội bộ | Nối vào ghi chú `survivor` (cách hai dòng), hoặc chép nếu `survivor` trống |
| `merged` đã đến, `survivor` chưa | `survivor` đã đến |
| `picture` = `merged` và `merged` có ảnh | `survivor` dùng ảnh của `merged`; ảnh cũ của `survivor` được đánh dấu để dọn |
| Còn lại | Ảnh của `merged` (nếu có) được đánh dấu để dọn |
| `availability` = `merged` | Xóa lịch rảnh `survivor`; chuyển lịch của `merged` sang |
| Còn lại | Xóa lịch rảnh `merged` |
| Câu trả lời: chọn `merged`, hoặc không chọn và `survivor` chưa có | Thay / chuyển câu trả lời sang `survivor` |
| Câu trả lời: còn lại | Xóa câu trả lời của `merged` |
| Vai trò trên bài `survivor` đã có | Xóa vai trò |
| Vai trò khác | Chuyển sang `survivor` |
| Luôn luôn | Chuyển phản hồi và thư đã gửi sang `survivor` |
