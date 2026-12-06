# Kiểm thử Hộp đen hợp nhất — V2-091 (`User.get_speaker`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_091_User_get_speaker.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Danh sách diễn giả tải sẵn (`self._speakers`) | Số lượng phần tử (bước nhảy 1) | 3 diễn giả | `0` (cận biên `1-1`, không thể < 0), `1` (biên `== 1`), `2` (cận biên `1+1`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bộ nhớ đệm diễn giả (`self.speaker_cache`), Hồ sơ diễn giả trong CSDL (`self.profiles`), Tự tạo hồ sơ khi thiếu (`create`), Nguồn gốc hồ sơ (`origin`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ nhớ đệm diễn giả (`self.speaker_cache`) | P1: chứa event.pk (trúng cache); P2: không chứa event.pk (trượt cache) | — |
| Danh sách diễn giả tải sẵn (`self._speakers`) | P1: không có thuộc tính _speakers; P2: có 1 phần tử với event_id == event.pk; P3: có 1 phần tử với event_id != event.pk; P4: có độ dài != 1 (0 hoặc ≥2) | — |
| Hồ sơ diễn giả trong CSDL (`self.profiles`) | P1: tồn tại hồ sơ cho event; P2: không tồn tại (ObjectDoesNotExist) | — |
| Tự tạo hồ sơ khi thiếu (`create`) | P1: True (tạo mới khi thiếu); P2: False (trả về None khi thiếu) | — |
| Nguồn gốc hồ sơ (`origin`) | P1: mặc định SpeakerProfileOrigin.CFP; P2: giá trị SpeakerProfileOrigin khác | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-091-BB-01` | Phân hoạch | speaker_cache: P1 | self.speaker_cache={10: cached_spk} | User.get_speaker(self, event(pk=10)) | Trả về cached_spk, không truy vấn self.profiles | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-02` | Phân hoạch | speaker_cache: P2; _speakers: P2 (len=1, khớp event_id) | self._speakers=[spk(event_id=10)], speaker_cache={} | User.get_speaker(self, event(pk=10)) | Lưu vào speaker_cache[10] và trả về spk, không truy vấn self.profiles | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-03` | Phân hoạch | speaker_cache: P2; _speakers: P3 (len=1, lệch event_id); profiles: P1 | self._speakers=[spk(event_id=99)], profiles trả về db_spk | User.get_speaker(self, event(pk=10)) | Truy vấn DB, gán db_spk.user=self, db_spk.event=event, lưu speaker_cache[10], trả về db_spk | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-04` | Phân hoạch | speaker_cache: P2; _speakers: P1 (không có); profiles: P1 | Không có _speakers, profiles trả về db_spk | User.get_speaker(self, event(pk=10)) | Gán user, event, cập nhật speaker_cache[10], trả về db_spk | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-05` | Phân hoạch | speaker_cache: P2; _speakers: P1; profiles: P2; create: P2 (False) | profiles.get ném ObjectDoesNotExist | User.get_speaker(self, event(pk=10), create=False) | Trả về None, không ghi speaker_cache[10], không tạo SpeakerProfile | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-06` | Phân hoạch | speaker_cache: P2; _speakers: P1; profiles: P2; create: P1 (True); origin: P2 | profiles.get ném ObjectDoesNotExist, self.name="Alice" | User.get_speaker(self, event(pk=10), create=True, origin="manual") | Tạo SpeakerProfile(event=event, user=self, name="Alice", origin="manual"), gọi save(), lưu speaker_cache[10], trả về hồ sơ mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-07` | Cận biên | len(self._speakers) == 0 (1 - 1, P4) | self._speakers=[], profiles trả về db_spk | User.get_speaker(self, event(pk=10)) | Bỏ qua _speakers, truy vấn self.profiles và trả về db_spk | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-08` | Biên | len(self._speakers) == 1 (biên đúng == 1, P2) | self._speakers=[prefetched(event_id=10)] | User.get_speaker(self, event(pk=10)) | Dùng trực tiếp prefetched, lưu vào speaker_cache[10], không truy vấn self.profiles | Đúng như kết quả mong đợi | **Pass** |
| `V2-091-BB-09` | Cận biên | len(self._speakers) == 2 (1 + 1, P4) | self._speakers=[spk1(event_id=10), spk2(event_id=11)], profiles trả về db_spk | User.get_speaker(self, event(pk=10)) | Bỏ qua _speakers do len != 1, truy vấn self.profiles và trả về db_spk | Đúng như kết quả mong đợi | **Pass** |
