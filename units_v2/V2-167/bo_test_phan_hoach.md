# V2-167 · `apply_timezone_edit` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/event.py` (dòng 408–421)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_167_apply_timezone_edit.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``event.wip_schedule.talks` (số slot có `start != None`)`, `chênh lệch múi giờ (`old_event.tz` so với `event.tz`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``event.wip_schedule.talks` (số slot có `start != None`)`, `chênh lệch múi giờ (`old_event.tz` so với `event.tz`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `event.wip_schedule.talks` (số slot có `start != None`) | P1: 0 slot (`first()` là `None`) → thoát sớm, không gọi `_move_slots`; P2: ≥1 slot → tính chênh lệch múi giờ | không có | 0 slot (Biên), 1 slot (Cận biên) |
| chênh lệch múi giờ (`old_event.tz` so với `event.tz`) | P1: cùng offset (`delta == 0`) → không gọi `_move_slots`; P2: `old_event.tz` lớn hơn `event.tz` (`delta > 0`) → gọi `_move_slots(event, delta, past=True)`; P3: `old_event.tz` nhỏ hơn `event.tz` (`delta < 0`) → gọi `_move_slots(event, delta, past=True)` | không có | chênh lệch offset (độ phân giải phút theo `_make_naive`): `0 phút` (Biên), `+1 phút` và `-1 phút` (Cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-167-BB-01 | talks: P1 | Không có talk slot nào có `start != None` | `event(tz=UTC+2)`, `old_event(tz=UTC)` | Không gọi `_move_slots`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-167-BB-02 | talks: P2; chênh lệch tz: P1 | `first_slot.start = 2026-06-10 10:00:00+00:00` | `event(tz=UTC+2)`, `old_event(tz=UTC+2)` | `delta == 0`, không gọi `_move_slots`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-167-BB-03 | talks: P2; chênh lệch tz: P2 | `first_slot.start = 2026-06-10 10:00:00+00:00` | `event(tz=UTC)`, `old_event(tz=UTC+2)` | Gọi `_move_slots(event, timedelta(hours=2), past=True)` | Đúng như kết quả mong đợi | Pass |
| V2-167-BB-04 | talks: P2; chênh lệch tz: P3 | `first_slot.start = 2026-06-10 10:00:00+00:00` | `event(tz=UTC+3)`, `old_event(tz=UTC+1)` | Gọi `_move_slots(event, timedelta(hours=-2), past=True)` | Đúng như kết quả mong đợi | Pass |
