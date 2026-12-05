# V2-091 · `User.get_speaker` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/user.py` (dòng 207–236)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_091_User_get_speaker.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self._speakers``, ``self.speaker_cache``, ``self.profiles``, ``create``, ``origin``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self._speakers``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.speaker_cache` | P1: chứa `event.pk` (cache hit); P2: không chứa `event.pk` (cache miss) | — | không có biên số – chỉ phân hoạch |
| `self._speakers` | P1: không có thuộc tính `_speakers`; P2: có `_speakers` gồm 1 phần tử với `event_id == event.pk`; P3: có `_speakers` gồm 1 phần tử với `event_id != event.pk`; P4: có `_speakers` với độ dài `!= 1` (0 hoặc ≥2) | — | `len(self._speakers)`: `0` (Cận biên `1-1`), `1` (Biên), `2` (Cận biên `1+1`) |
| `self.profiles` | P1: tồn tại hồ sơ cho `event`; P2: không tồn tại (`ObjectDoesNotExist`) | — | không có biên số – chỉ phân hoạch |
| `create` | P1: `True` (tạo mới khi thiếu); P2: `False` (trả về `None` khi thiếu) | — | không có biên số – bool |
| `origin` | P1: mặc định `SpeakerProfileOrigin.CFP`; P2: giá trị `SpeakerProfileOrigin` khác | — | không có biên số – Enum |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-091-BB-01 | `speaker_cache`: P1 | `self.speaker_cache={10: cached_spk}` | `User.get_speaker(self, event(pk=10))` | Trả về `cached_spk`, không truy vấn `self.profiles` | Đúng như kết quả mong đợi | Pass |
| V2-091-BB-02 | `speaker_cache`: P2; `_speakers`: P2 (`len=1`, khớp `event_id`) | `self._speakers=[spk(event_id=10)]`, `speaker_cache={}` | `User.get_speaker(self, event(pk=10))` | Lưu vào `speaker_cache[10]` và trả về `spk`, không truy vấn `self.profiles` | Đúng như kết quả mong đợi | Pass |
| V2-091-BB-03 | `speaker_cache`: P2; `_speakers`: P3 (`len=1`, lệch `event_id`); `profiles`: P1 | `self._speakers=[spk(event_id=99)]`, `profiles` trả về `db_spk` | `User.get_speaker(self, event(pk=10))` | Truy vấn DB, gán `db_spk.user=self`, `db_spk.event=event`, lưu `speaker_cache[10]`, trả về `db_spk` | Đúng như kết quả mong đợi | Pass |
| V2-091-BB-04 | `speaker_cache`: P2; `_speakers`: P1 (không có); `profiles`: P1 | Không có `_speakers`, `profiles` trả về `db_spk` | `User.get_speaker(self, event(pk=10))` | Gán `user`, `event`, cập nhật `speaker_cache[10]`, trả về `db_spk` | Đúng như kết quả mong đợi | Pass |
| V2-091-BB-05 | `speaker_cache`: P2; `_speakers`: P1; `profiles`: P2; `create`: P2 (`False`) | `profiles.get` ném `ObjectDoesNotExist` | `User.get_speaker(self, event(pk=10), create=False)` | Trả về `None`, không ghi `speaker_cache[10]`, không tạo `SpeakerProfile` | Đúng như kết quả mong đợi | Pass |
| V2-091-BB-06 | `speaker_cache`: P2; `_speakers`: P1; `profiles`: P2; `create`: P1 (`True`); `origin`: P2 | `profiles.get` ném `ObjectDoesNotExist`, `self.name="Alice"` | `User.get_speaker(self, event(pk=10), create=True, origin="manual")` | Tạo `SpeakerProfile(event=event, user=self, name="Alice", origin="manual")`, gọi `save()`, lưu `speaker_cache[10]`, trả về hồ sơ mới | Đúng như kết quả mong đợi | Pass |
