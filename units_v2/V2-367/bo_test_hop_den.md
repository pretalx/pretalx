# Kiểm thử Hộp đen hợp nhất — V2-367 (`SpeakerAvailabilityForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_367_SpeakerAvailabilityForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event | P1: đối tượng event có cfp.request_availabilities=True; P2: đối tượng event có cfp.request_availabilities=False; P3: event=None | — |
| Speaker | P1: đối tượng speaker hợp lệ (truthy); P2: speaker=None | — |
| Event.cfp.require_availabilities | P1: True; P2: False | — (kiểu bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-367-BB-01` | Phân hoạch | event: P1; speaker: P1; require_availabilities: P1 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=True, required=True), speaker=speaker) | self.fields["availabilities"] được tạo với event=event, instance=speaker, required=True, label=_("Availability") | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-02` | Phân hoạch | event: P1; speaker: P1; require_availabilities: P2 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=True, required=False), speaker=speaker) | self.fields["availabilities"] được tạo với required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-03` | Phân hoạch | event: P2; speaker: P1 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=False), speaker=speaker) | Không thêm "availabilities" vào self.fields; không gọi AvailabilitiesField | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-04` | Phân hoạch | event: P3; speaker: P1 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=None, speaker=speaker) | Không thêm "availabilities" vào self.fields; self.event is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-05` | Phân hoạch | event: P1; speaker: P2 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=True), speaker=None) | Không thêm "availabilities" vào self.fields; self.speaker is None | Đúng như kết quả mong đợi | **Pass** |
