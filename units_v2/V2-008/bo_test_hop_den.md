# Kiểm thử Hộp đen hợp nhất — V2-008 (`ScheduleData.data`)

- **File nguồn:** `src/pretalx/schedule/interfaces/exporters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_008_ScheduleData_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số ngày event (date_to - date_from + 1) | date (YYYY-MM-DD) (ε = 1 ngày) | mức bình thường giữa vùng hợp lệ | số ngày: 1, 2, 3 |
| Talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from) | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | hour: 02:59, 03:00, 03:01; mốc DAY_START_HOUR 04:00 |
| Ngày của talk so với khoảng event | date (YYYY-MM-DD) (ε = 1 ngày) | mức bình thường giữa vùng hợp lệ | date_from-1, date_from, date_to, date_to+1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.with_accepted, Self.talks_filter, With_resources / with_tags / flag attendee_signup, Talk.start / talk.room, Talk.submission & with_breaks, Room.position.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số ngày event (date_to - date_from + 1) | P1: 1 ngày; P2: nhiều ngày | — |
| Self.with_accepted | P1: True (mọi slot); P2: False (chỉ is_visible) | — |
| Self.talks_filter | P1: None; P2: Q(...) | — |
| With_resources / with_tags / flag attendee_signup | P1: True; P2: False | — |
| Talk.start / talk.room | P1: có | P2: start None; P3: room None |
| Talk.submission & with_breaks | P1: có submission; P2: break + with_breaks=True | P3: break + with_breaks=False (bỏ) |
| Talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from) | P1: hour>=3; P2: hour<3 ngày >date_from (về ngày trước); P3: hour<3 tại date_from (giữ) | — |
| Ngày của talk so với khoảng event | P1: trong [date_from, date_to] | P2: trước date_from; P3: sau date_to |
| Room.position | P1: số; P2: None (dùng room.id) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (16 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U014-BB-01` | Phân hoạch | so_ngay: P2; with_accepted: P2; talks_filter: P1; options: P1; talk: P1; break: P1; hour: P1; ngay: P1; position: P1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; attendee_signup bật; Room A position=2 (id 5), Room B position=None (id 1); T1 hiển thị 06-10 10:00-11:00 room A; T2 hiển thị 06-10 14:00-15:00 room B; talk ẩn H 06-10 12:00 room A | ScheduleData(event, schedule, with_accepted=False, with_resources=True, with_tags=True).data | 3 phần tử index 1..3; ngày 1 rooms theo thứ tự [B (key 1), A (key 2)]; A talks [T1], B talks [T2]; H không xuất hiện; first_start=10:00, last_end=15:00 (local) | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-02` | Phân hoạch | so_ngay: P2; with_accepted: P1; talks_filter: P2; options: P2; break: P2; hour: P2; position: P2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; attendee_signup tắt; Room R1 (position None), R2; talk ẩn H 06-10 10:00 R1; break 06-10 12:00 R1; T3 local 2026-06-11 02:59 R1; T4 06-10 10:00 R2 | ScheduleData(event, schedule, with_accepted=True, with_breaks=True, with_resources=False, with_tags=False, talks_filter=Q(room=R1)).data | Ngày 1 (2026-06-10) chỉ có room R1 với talks [H, break, T3] (T3 gán về ngày trước); R2/T4 không xuất hiện | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-03` | Phân hoạch | so_ngay: P1; hour: P3 | Event date_from=date_to=2026-06-10, tz Europe/Berlin | Talk local 2026-06-10 01:00 (tại date_from); data | Đúng 1 phần tử index 1; talk giữ ở ngày 2026-06-10 | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-04` | Phân hoạch | talk: P2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Slot start=None (có submission, room) | Slot bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-05` | Phân hoạch | talk: P3 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Slot room=None (có submission, start 06-10 10:00) | Slot bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-06` | Phân hoạch | break: P3 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; Break 12:00 ngày 1 | with_breaks=False | Break không có | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-07` | Biên | so_ngay: 3 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; không talk | ScheduleData(event, schedule).data | 3 phần tử index 1..3; ngày 1 start=2026-06-10 04:00+02:00, end=2026-06-11 03:59+02:00; rooms []; first_start/last_end None | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-08` | Biên | so_ngay: 1 | date_from=date_to=2026-06-10 | data | Đúng 1 phần tử index 1 | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-09` | Biên | hour: 03:00 ngày 2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk local 2026-06-11 03:00; data | Đặc tả hợp lý: thuộc ngày 1 (vì ngày 1 end=06-11 03:59, DAY_START_HOUR=4); thực tế gán ngày 2 [NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00–03:59 rơi vào ngày sau] | XFAIL (NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00 rơi vào ngày sau) | **XFAIL** |
| `U014-BB-10` | Biên | ngay: P1 / date_from | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-10 10:00; data | Có trong ngày index 1 | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-11` | Biên | ngay: P1 / date_to | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-12 10:00; data | Có trong ngày index 3 | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-12` | Cận biên | so_ngay: 2 | Event date_from=2026-06-10, date_to=2026-06-11 | data | Đúng 2 phần tử index 1, 2 | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-13` | Cận biên | hour: 02:59 ngày 2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk local 2026-06-11 02:59; data | Gán về ngày 2026-06-10 (index 1) | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-14` | Cận biên | hour: 03:01 ngày 2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk local 2026-06-11 03:01; data | Đặc tả hợp lý: thuộc ngày 1 (trước 04:00); thực tế gán ngày 2026-06-11 (index 2) [NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00–03:59 rơi vào ngày sau] | XFAIL (NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:01 rơi vào ngày sau) | **XFAIL** |
| `U014-BB-15` | Cận biên | ngay: P2 / date_from-1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-09 10:00; data | Bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `U014-BB-16` | Cận biên | ngay: P3 / date_to+1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-13 10:00; data | Bị bỏ qua (không có day_data) | Đúng như kết quả mong đợi | **Pass** |
