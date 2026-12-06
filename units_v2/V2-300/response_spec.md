# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-300` (`Recipient.get_display_name`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/recipient.py`

Dưới đây là đặc tả Input / Output của unit `Recipient.get_display_name` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-300 `Recipient.get_display_name`
`mail/domain/recipient.py:45-49` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._speaker` | thuộc tính `self` | `SpeakerProfile \| None` | đối tượng speaker có sẵn; `None` |
| `self.user` | thuộc tính `self` | `User` | đối tượng user có `get_speaker(event, create=False)` và `get_display_name(allow_empty=...)` |
| `event` | tham số | `Event \| None` | `None` (mặc định); đối tượng event |
| `allow_empty` | tham số | `bool` | `False` (mặc định); `True` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self._speaker` khác `None` | Trả về `self._speaker.get_display_name(allow_empty=allow_empty)` (không gọi `self.user.get_speaker`) |
| `self._speaker is None` và `event is not None` và `self.user.get_speaker(event, create=False)` trả về speaker | Trả về `speaker.get_display_name(allow_empty=allow_empty)` |
| `self._speaker is None` và `event is not None` và `self.user.get_speaker(event, create=False)` trả về `None` | Trả về `self.user.get_display_name(allow_empty=allow_empty)` |
| `self._speaker is None` và `event is None` | Trả về `self.user.get_display_name(allow_empty=allow_empty)` |
