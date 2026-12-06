# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-359` (`submitters_for_event`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/domain/queries/profile.py`

Dưới đây là đặc tả Input / Output của unit `submitters_for_event` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-359 `submitters_for_event`
`person/domain/queries/profile.py:81-99` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | đối tượng sự kiện có `event.submissions.all()` |
| `include_bare` | tham số (mặc định `False`) | `bool` | `False` (chỉ lấy speaker có submission không phải nháp); `True` (bao gồm thêm speaker chưa có submission thuộc nguồn `ORGA` hoặc `IMPORT`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `include_bare=False` | QuerySet `SpeakerProfile.objects.filter(Q(submissions__in=event.submissions.all()), event=event).select_related("event", "user", "profile_picture").order_by("id").distinct()` |
| `include_bare=True` | QuerySet như trên nhưng điều kiện lọc gộp thêm `\| Q(submissions__isnull=True, origin__in=(SpeakerProfileOrigin.ORGA, SpeakerProfileOrigin.IMPORT))` |
| `event` không có thuộc tính `submissions` (ví dụ `None`) | Ném `AttributeError` |
