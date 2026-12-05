# Bộ kiểm thử Hộp đen hợp nhất — V2-091 (`User.get_speaker`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_091_User_get_speaker.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self._speakers` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(self._speakers)`: `0` (Cận biên `1-1`), `1` (Biên), `2` (Cận biên `1+1`).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.speaker_cache`, `self.profiles`, `create`, `origin`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.speaker_cache` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: chứa event.pk (cache hit); P2: không chứa event.pk (cache miss) | — | Không có biên số – chỉ phân hoạch |
| `self._speakers` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không có thuộc tính _speakers; P2: có _speakers gồm 1 phần tử với event_id == event.pk; P3: có _speakers gồm 1 phần tử với event_id != event.pk; P4: có _speakers với độ dài != 1 (0 hoặc ≥2) | — | `len(self._speakers)`: `0` (Cận biên `1-1`), `1` (Biên), `2` (Cận biên `1+1`) |
| `self.profiles` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: tồn tại hồ sơ cho event; P2: không tồn tại (ObjectDoesNotExist) | — | Không có biên số – chỉ phân hoạch |
| `create` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True (tạo mới khi thiếu); P2: False (trả về None khi thiếu) | — | Không có biên số – chỉ phân hoạch |
| `origin` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: mặc định SpeakerProfileOrigin.CFP; P2: giá trị SpeakerProfileOrigin khác | — | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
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
