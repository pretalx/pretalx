# U175 · `build_slot_vevent` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/ical.py` (dòng 25–51)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U175_build_slot_vevent.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| slot.start / slot.local_end / slot.room / slot.submission | P1: tất cả có giá trị | P2: start None; P3: local_end None; P4: room None; P5: submission None | không có biên số – chỉ phân hoạch |
| creation_time | P1: None (dùng now UTC); P2: datetime truyền vào |  | không có biên số – chỉ phân hoạch |
| netloc | P1: None (get_netloc(event)); P2: chuỗi truyền vào |  | không có biên số – chỉ phân hoạch |
| chuỗi có ký tự điều khiển (title/room/abstract) | P1: không; P2: có (\x00-\x1f) |  | không có biên số – chỉ phân hoạch |
| id_suffix | P1: '' ; P2: '-0'/'-1' (present_multiple_times) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U175-BB-01 | slot: P1; creation: P2; netloc: P2; control: P1; id_suffix: P1 | Slot S code 'ABC', title 'Talk', speaker 'Jane', room 'Hall', event slug 'conf', start 2026-06-10 10:00 | build_slot_vevent(S, cal, creation_time=T0, netloc='example.org') | cal có 1 VEVENT: summary 'Talk - Jane', dtstamp T0, location 'Hall', uid 'pretalx-conf-ABC@example.org', dtstart/dtend local, description=abstract, url=public url | Đúng như kết quả mong đợi | Pass |
| U175-BB-02 | slot: P1; creation: P1; netloc: P1; control: P2; id_suffix: P2 | Mock now UTC = 2026-06-01T00:00Z; site url https://pretalx.example; flag present_multiple_times, S có 2 slot, đây là slot thứ 2; title 'Tal\x07k', room 'Ha\x00ll' | build_slot_vevent(S, cal) (creation_time=None, netloc=None) | dtstamp = 2026-06-01T00:00Z; uid 'pretalx-conf-ABC-1@pretalx.example'; summary 'Talk - Jane', location 'Hall' (đã loại ký tự điều khiển) | Đúng như kết quả mong đợi | Pass |
| U175-BB-03 | slot: P2 | start=None | build_slot_vevent(S, cal) | Không thêm component; trả về None | Đúng như kết quả mong đợi | Pass |
| U175-BB-04 | slot: P3 | end=None và submission không duration (local_end None) | build_slot_vevent(S, cal) | Không thêm component [NGHI LỖI: TalkSlot.real_end ném TypeError khi end=None và duration=None] | XFAIL (NGHI LỖI: real_end gây TypeError khi end=None và duration=None thay vì trả None) | XFAIL |
| U175-BB-05 | slot: P4 | room=None | build_slot_vevent(S, cal) | Không thêm component | Đúng như kết quả mong đợi | Pass |
| U175-BB-06 | slot: P5 | Break submission=None | build_slot_vevent(S, cal) | Không thêm component | Đúng như kết quả mong đợi | Pass |
