# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-301` (`Recipient.get_locale_for_event`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/domain/recipient.py`

Dưới đây là đặc tả Input / Output của unit `Recipient.get_locale_for_event` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-301 `Recipient.get_locale_for_event`
`mail/domain/recipient.py:57-60` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self._speaker` | thuộc tính `self` | `SpeakerProfile \| None` | đối tượng speaker có thuộc tính `effective_locale`; `None` |
| `self.user` | thuộc tính `self` | `User` | đối tượng user có phương thức `get_locale_for_event(event)` |
| `event` | tham số | `Event` | đối tượng event |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self._speaker` khác `None` (truthy) | Trả về `self._speaker.effective_locale` (không gọi `self.user.get_locale_for_event`) |
| `self._speaker` là `None` (falsy) | Trả về kết quả của `self.user.get_locale_for_event(event)` |
