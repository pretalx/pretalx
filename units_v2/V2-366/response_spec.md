# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-366` (`SpeakerInformationForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/information.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerInformationForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-366 `SpeakerInformationForm.__init__`
`person/interfaces/forms/information.py:13-20` · hàm khởi tạo (`__init__`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số keyword bắt buộc | Event (đối tượng sự kiện) | hợp lệ (có `submission_types.all()`, `tracks.all()`, `has_active_tracks`); hoặc `None` |
| `event.has_active_tracks` | thuộc tính tham số `event` | bool | `True` (có track đang hoạt động); `False` (không có track hoạt động) |
| `*args`, `**kwargs` | tham số | tuple / dict | chuyển tiếp cho `super().__init__(*args, event=event, **kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event` hợp lệ, `event.has_active_tracks == True` | Gán `self.instance.event = event`, `self.fields["limit_types"].queryset = event.submission_types.all()`, `self.fields["limit_tracks"].queryset = event.tracks.all()` |
| `event` hợp lệ, `event.has_active_tracks == False` | Gán `self.instance.event = event`, `self.fields["limit_types"].queryset = event.submission_types.all()`, xóa trường `"limit_tracks"` khỏi `self.fields` |
| `event is None` | Ném `AttributeError` khi truy cập `event.submission_types` |
