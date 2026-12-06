# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-367` (`SpeakerAvailabilityForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/profile.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerAvailabilityForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-367 `SpeakerAvailabilityForm.__init__`
`person/interfaces/forms/profile.py:187-198` · hàm khởi tạo (`__init__`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | Event \| None | `None`; hoặc đối tượng `event` có `cfp.request_availabilities` và `cfp.require_availabilities` |
| `speaker` | tham số | SpeakerProfile / User \| None | `None`; hoặc đối tượng diễn giả hợp lệ |
| `event.cfp.request_availabilities` | thuộc tính tham số `event` | bool | `True` (yêu cầu khai báo lịch rảnh); `False` (không yêu cầu) |
| `event.cfp.require_availabilities` | thuộc tính tham số `event` | bool | `True` / `False` (truyền làm cờ `required` cho `AvailabilitiesField`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event` truthy, `speaker` truthy và `event.cfp.request_availabilities` là `True` | Gán `self.event = event`, `self.speaker = speaker`, gọi `super().__init__(*args, **kwargs)`, và thêm `self.fields["availabilities"] = AvailabilitiesField(event=event, instance=speaker, required=event.cfp.require_availabilities, label=_("Availability"))` |
| Một trong `event` là `None`, `speaker` là `None`, hoặc `event.cfp.request_availabilities` là `False` | Gán `self.event = event`, `self.speaker = speaker`, gọi `super().__init__(*args, **kwargs)`, không thêm trường `"availabilities"` vào `self.fields` |
