# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-091` (`User.get_speaker`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/models/user.py`

Dưới đây là đặc tả Input / Output của unit `User.get_speaker` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-091 `User.get_speaker`
`person/models/user.py:207-236` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | Event | đối tượng sự kiện có thuộc tính `.pk` |
| `create` | tham số (mặc định `True`) | bool | `True` (tạo mới khi chưa có hồ sơ), `False` (trả về `None` khi chưa có) |
| `origin` | tham số (mặc định `SpeakerProfileOrigin.CFP`) | SpeakerProfileOrigin | giá trị enum `SpeakerProfileOrigin` (chỉ áp dụng khi tạo mới) |
| `self.speaker_cache` | trạng thái `self` | dict[int, SpeakerProfile] | chứa `event.pk` (trúng cache) hoặc không chứa |
| `self._speakers` | trạng thái `self` (tùy chọn) | list[SpeakerProfile] | không có thuộc tính; danh sách 0 phần tử; danh sách 1 phần tử (`event_id == event.pk` hoặc `!= event.pk`); danh sách ≥2 phần tử |
| `self.profiles` | trạng thái `self` | Manager/QuerySet | tìm thấy hồ sơ cho `event`; hoặc ném `ObjectDoesNotExist` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event.pk` có trong `self.speaker_cache` | Trả về ngay đối tượng từ cache, không truy vấn DB |
| Không có trong cache, có `self._speakers` với đúng 1 phần tử có `event_id == event.pk` | Lưu vào `self.speaker_cache[event.pk]` và trả về phần tử đó |
| Không thỏa hai trường hợp trên, `self.profiles.select_related("profile_picture").get(event=event)` thành công | Gán `speaker.user = self`, `speaker.event = event`, lưu vào `self.speaker_cache[event.pk]` và trả về `speaker` |
| Truy vấn ném `ObjectDoesNotExist` và `create=False` | Trả về `None`, không ghi cache và không tạo `SpeakerProfile` |
| Truy vấn ném `ObjectDoesNotExist` và `create=True` | Tạo mới `SpeakerProfile(event=event, user=self, name=self.name, origin=origin)`, gọi `speaker.save()`, lưu vào `self.speaker_cache[event.pk]` và trả về `speaker` |
