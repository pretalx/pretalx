# U211 · `apply_date_edit` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/event.py` (dòng 361–391)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U211_apply_date_edit.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| wip_schedule có talk start not null | P1: có ≥1 talk đã xếp lịch; P2: không có | - | số talk đã xếp: 0, 1 |
| Input [event, old_event] → start_delta (date_from mới - cũ) | P1: 0; P2: ≠0 | - | -1 ngày, 0, +1 ngày |
| Input [event, old_event] → end_delta (date_to mới - cũ) | P1: 0; P2: ≠0 | - | -1 ngày, 0, +1 ngày |
| độ dài mới so với cũ | P1: ngắn hơn (shortened); P2: bằng; P3: dài hơn | - | độ dài: cũ-1 ngày, cũ, cũ+1 ngày |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U211-BB-01 | wip_schedule có talk start not null: P1; start_delta (date_from mới - cũ): P2; end_delta (date_to mới - cũ): P2; độ dài mới so với cũ: P2 | 1 slot start 2026-06-10 10:00; old 06-10→06-12 | new 06-11→06-13 (dời +1 ngày) | _move_slots(event, 1 ngày) được gọi; slot dời sang 2026-06-11 10:00; không slot nào bị bỏ xếp | Đúng như kết quả mong đợi | Pass |
| U211-BB-02 | wip_schedule có talk start not null: P1; start_delta (date_from mới - cũ): P2; end_delta (date_to mới - cũ): P2; độ dài mới so với cũ: P1 | slot 06-10 10:00 và 06-12 10:00; old 06-10→06-12 | new 06-12→06-13 (start_delta=+2 ngày, end_delta=+1 ngày, ngắn hơn 1 ngày) | _move_slots(+2 ngày): slot 06-10→06-12, 06-12→06-14; sau đó slot 06-14 nằm ngoài [06-12,06-13] bị bỏ xếp (start/end/room=None) | Đúng như kết quả mong đợi | Pass |
| U211-BB-03 | wip_schedule có talk start not null: P1; start_delta (date_from mới - cũ): P1; end_delta (date_to mới - cũ): P2; độ dài mới so với cũ: P3 | 1 slot 06-11 10:00; Availability 06-10 09:00-17:00; old 06-10→06-12 | new 06-10→06-14 (end +2 ngày) | Không gọi _move_slots; không slot nào bị bỏ xếp; Availability không đổi | Đúng như kết quả mong đợi | Pass |
| U211-BB-04 | wip_schedule có talk start not null: P2; start_delta (date_from mới - cũ): P2; end_delta (date_to mới - cũ): P1; độ dài mới so với cũ: P1 | wip_schedule không có slot nào có start (chỉ slot chưa xếp) | old 06-10→06-12; new 06-11→06-12 | Return None sớm; không gọi _move_slots; không thay đổi slot/Availability | Đúng như kết quả mong đợi | Pass |
