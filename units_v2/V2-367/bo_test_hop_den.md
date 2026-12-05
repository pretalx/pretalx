# Bộ kiểm thử Hộp đen hợp nhất — V2-367 (`SpeakerAvailabilityForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_367_SpeakerAvailabilityForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event`, `speaker`, `event.cfp.require_availabilities`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng event có cfp.request_availabilities=True; P2: đối tượng event có cfp.request_availabilities=False; P3: event=None | — | không có biên số – chỉ phân hoạch |
| `speaker` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng speaker hợp lệ (truthy); P2: speaker=None | — | không có biên số – chỉ phân hoạch |
| `event.cfp.require_availabilities` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: True; P2: False | — (kiểu bool) | bool không có biên |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-367-BB-01` | Phân hoạch | event: P1; speaker: P1; require_availabilities: P1 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=True, required=True), speaker=speaker) | self.fields["availabilities"] được tạo với event=event, instance=speaker, required=True, label=_("Availability") | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-02` | Phân hoạch | event: P1; speaker: P1; require_availabilities: P2 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=True, required=False), speaker=speaker) | self.fields["availabilities"] được tạo với required=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-03` | Phân hoạch | event: P2; speaker: P1 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=False), speaker=speaker) | Không thêm "availabilities" vào self.fields; không gọi AvailabilitiesField | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-04` | Phân hoạch | event: P3; speaker: P1 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=None, speaker=speaker) | Không thêm "availabilities" vào self.fields; self.event is None | Đúng như kết quả mong đợi | **Pass** |
| `V2-367-BB-05` | Phân hoạch | event: P1; speaker: P2 | forms.Form.__init__ và AvailabilitiesField được stub | SpeakerAvailabilityForm(event=event(req=True), speaker=None) | Không thêm "availabilities" vào self.fields; self.speaker is None | Đúng như kết quả mong đợi | **Pass** |
