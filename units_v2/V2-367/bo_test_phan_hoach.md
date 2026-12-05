# V2-367 · `SpeakerAvailabilityForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 187–198)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_367_SpeakerAvailabilityForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event``, ``speaker``, ``event.cfp.require_availabilities``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event` | P1: đối tượng `event` có `cfp.request_availabilities=True`; P2: đối tượng `event` có `cfp.request_availabilities=False`; P3: `event=None` | — | không có biên số – chỉ phân hoạch |
| `speaker` | P1: đối tượng `speaker` hợp lệ (truthy); P2: `speaker=None` | — | không có biên số – chỉ phân hoạch |
| `event.cfp.require_availabilities` | P1: `True`; P2: `False` | — (kiểu bool) | `bool` không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-367-BB-01 | event: P1; speaker: P1; require_availabilities: P1 | `forms.Form.__init__` và `AvailabilitiesField` được stub | `SpeakerAvailabilityForm(event=event(req=True, required=True), speaker=speaker)` | `self.fields["availabilities"]` được tạo với `event=event, instance=speaker, required=True, label=_("Availability")` | Đúng như kết quả mong đợi | Pass |
| V2-367-BB-02 | event: P1; speaker: P1; require_availabilities: P2 | `forms.Form.__init__` và `AvailabilitiesField` được stub | `SpeakerAvailabilityForm(event=event(req=True, required=False), speaker=speaker)` | `self.fields["availabilities"]` được tạo với `required=False` | Đúng như kết quả mong đợi | Pass |
| V2-367-BB-03 | event: P2; speaker: P1 | `forms.Form.__init__` và `AvailabilitiesField` được stub | `SpeakerAvailabilityForm(event=event(req=False), speaker=speaker)` | Không thêm `"availabilities"` vào `self.fields`; không gọi `AvailabilitiesField` | Đúng như kết quả mong đợi | Pass |
| V2-367-BB-04 | event: P3; speaker: P1 | `forms.Form.__init__` và `AvailabilitiesField` được stub | `SpeakerAvailabilityForm(event=None, speaker=speaker)` | Không thêm `"availabilities"` vào `self.fields`; `self.event is None` | Đúng như kết quả mong đợi | Pass |
| V2-367-BB-05 | event: P1; speaker: P2 | `forms.Form.__init__` và `AvailabilitiesField` được stub | `SpeakerAvailabilityForm(event=event(req=True), speaker=None)` | Không thêm `"availabilities"` vào `self.fields`; `self.speaker is None` | Đúng như kết quả mong đợi | Pass |
