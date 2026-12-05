# U014 · `ScheduleData.data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/interfaces/exporters.py` (dòng 65–147)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U014_ScheduleData_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `số ngày event (date_to - date_from + 1)`, `talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from)`, `ngày của talk so với khoảng event`, `self.with_accepted`, `self.talks_filter`, `with_resources / with_tags / flag attendee_signup`, `talk.start / talk.room`, `talk.submission & with_breaks`, `room.position`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`số ngày event (date_to - date_from + 1)`, `talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from)`, `ngày của talk so với khoảng event`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| số ngày event (date_to - date_from + 1) | P1: 1 ngày; P2: nhiều ngày |  | số ngày: 1, 2, 3 |
| self.with_accepted | P1: True (mọi slot); P2: False (chỉ is_visible) |  | không có biên số – chỉ phân hoạch |
| self.talks_filter | P1: None; P2: Q(...) |  | không có biên số – chỉ phân hoạch |
| with_resources / with_tags / flag attendee_signup | P1: True; P2: False |  | không có biên số – chỉ phân hoạch |
| talk.start / talk.room | P1: có | P2: start None; P3: room None | không có biên số – chỉ phân hoạch |
| talk.submission & with_breaks | P1: có submission; P2: break + with_breaks=True | P3: break + with_breaks=False (bỏ) | không có biên số – chỉ phân hoạch |
| talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from) | P1: hour>=3; P2: hour<3 ngày >date_from (về ngày trước); P3: hour<3 tại date_from (giữ) |  | hour: 02:59, 03:00, 03:01; mốc DAY_START_HOUR 04:00 |
| ngày của talk so với khoảng event | P1: trong [date_from, date_to] | P2: trước date_from; P3: sau date_to | date_from-1, date_from, date_to, date_to+1 |
| room.position | P1: số; P2: None (dùng room.id) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U014-BB-01 | so_ngay: P2; with_accepted: P2; talks_filter: P1; options: P1; talk: P1; break: P1; hour: P1; ngay: P1; position: P1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; attendee_signup bật; Room A position=2 (id 5), Room B position=None (id 1); T1 hiển thị 06-10 10:00-11:00 room A; T2 hiển thị 06-10 14:00-15:00 room B; talk ẩn H 06-10 12:00 room A | ScheduleData(event, schedule, with_accepted=False, with_resources=True, with_tags=True).data | 3 phần tử index 1..3; ngày 1 rooms theo thứ tự [B (key 1), A (key 2)]; A talks [T1], B talks [T2]; H không xuất hiện; first_start=10:00, last_end=15:00 (local) | Đúng như kết quả mong đợi | Pass |
| U014-BB-02 | so_ngay: P2; with_accepted: P1; talks_filter: P2; options: P2; break: P2; hour: P2; position: P2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; attendee_signup tắt; Room R1 (position None), R2; talk ẩn H 06-10 10:00 R1; break 06-10 12:00 R1; T3 local 2026-06-11 02:59 R1; T4 06-10 10:00 R2 | ScheduleData(event, schedule, with_accepted=True, with_breaks=True, with_resources=False, with_tags=False, talks_filter=Q(room=R1)).data | Ngày 1 (2026-06-10) chỉ có room R1 với talks [H, break, T3] (T3 gán về ngày trước); R2/T4 không xuất hiện | Đúng như kết quả mong đợi | Pass |
| U014-BB-03 | so_ngay: P1; hour: P3 | Event date_from=date_to=2026-06-10, tz Europe/Berlin | Talk local 2026-06-10 01:00 (tại date_from); data | Đúng 1 phần tử index 1; talk giữ ở ngày 2026-06-10 | Đúng như kết quả mong đợi | Pass |
| U014-BB-04 | talk: P2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Slot start=None (có submission, room) | Slot bị bỏ qua | Đúng như kết quả mong đợi | Pass |
| U014-BB-05 | talk: P3 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Slot room=None (có submission, start 06-10 10:00) | Slot bị bỏ qua | Đúng như kết quả mong đợi | Pass |
| U014-BB-06 | break: P3 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; Break 12:00 ngày 1 | with_breaks=False | Break không có | Đúng như kết quả mong đợi | Pass |
