# Kiểm thử Hộp đen hợp nhất — V2-167 (`apply_timezone_edit`)

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_167_apply_timezone_edit.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Event.wip_schedule.talks (số slot có start != None) | Ngày giờ (bước nhảy 1 giây) | mốc thời gian giữa khoảng hợp lệ | 0 slot (Biên), 1 slot (Cận biên) |
| Chênh lệch múi giờ (old_event.tz so với event.tz) | Ngày (bước nhảy 1 ngày) | mốc ngày giữa miền hợp lệ | chênh lệch offset (độ phân giải phút theo _make_naive): 0 phút (Biên), +1 phút và -1 phút (Cận biên) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event.wip_schedule.talks (số slot có start != None) | P1: 0 slot (first() là None) → thoát sớm, không gọi _move_slots; P2: ≥1 slot → tính chênh lệch múi giờ | không có |
| Chênh lệch múi giờ (old_event.tz so với event.tz) | P1: cùng offset (delta == 0) → không gọi _move_slots; P2: old_event.tz lớn hơn event.tz (delta > 0) → gọi _move_slots(event, delta, past=True); P3: old_event.tz nhỏ hơn event.tz (delta < 0) → gọi _move_slots(event, delta, past=True) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-167-BB-01` | Phân hoạch | talks: P1 | Không có talk slot nào có start != None | event(tz=UTC+2), old_event(tz=UTC) | Không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-02` | Phân hoạch | talks: P2; chênh lệch tz: P1 | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC+2), old_event(tz=UTC+2) | delta == 0, không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-03` | Phân hoạch | talks: P2; chênh lệch tz: P2 | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC), old_event(tz=UTC+2) | Gọi _move_slots(event, timedelta(hours=2), past=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-04` | Phân hoạch | talks: P2; chênh lệch tz: P3 | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC+3), old_event(tz=UTC+1) | Gọi _move_slots(event, timedelta(hours=-2), past=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-05` | Biên | talks: 0 slot (start != None) | wip_schedule.talks rỗng | event(tz=UTC+00:00), old_event(tz=UTC+00:01) | Không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-06` | Cận biên | talks: 1 slot (start != None); offset: +1 phút | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC), old_event(tz=UTC+00:01) | Gọi _move_slots(event, timedelta(minutes=1), past=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-07` | Biên | offset: 0 phút (delta == 0) | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC), old_event(tz=UTC) | Không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-08` | Cận biên | offset: -1 phút (delta == -1m) | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC+00:01), old_event(tz=UTC) | Gọi _move_slots(event, timedelta(minutes=-1), past=True) | Đúng như kết quả mong đợi | **Pass** |
