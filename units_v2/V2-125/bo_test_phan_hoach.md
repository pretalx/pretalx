# V2-125 · `copy_slot` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/slot.py` (dòng 66–75)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_125_copy_slot.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``slot._meta.fields``, ``schedule``, ``save``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``slot._meta.fields``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `slot._meta.fields` | P1: rỗng `[]`; P2: chỉ gồm `"id"` và/hoặc `"schedule"` (bỏ qua toàn bộ); P3: gồm trường thường (vd `room_id`, `start`) kèm `"id"` và `"schedule"` | — | số phần tử `slot._meta.fields`: 0, 1, 2 |
| `schedule` | P1: đối tượng lịch đích bất kỳ → gán vào `new_slot.schedule` | — | không có biên số – chỉ phân hoạch |
| `save` | P1: `True` → gọi `new_slot.save()`; P2: `False` → không gọi `new_slot.save()` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-125-BB-01 | fields: P1; schedule: P1; save: P1 | `TalkSlot` stub, `fields=[]` | `copy_slot(slot, schedule=target_sched)` | `new_slot.schedule is target_sched`, gọi `save()` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-125-BB-02 | fields: P2; schedule: P1; save: P2 | `fields=[id, schedule]`, `slot.id=10`, `slot.schedule="old"` | `copy_slot(slot, schedule=target_sched, save=False)` | Không sao chép `id` và `schedule` từ `slot`, `new_slot.schedule is target_sched`, không gọi `save()` | Đúng như kết quả mong đợi | Pass |
| V2-125-BB-03 | fields: P3; schedule: P1; save: P1 | `fields=[id, schedule, room, start]` | `copy_slot(slot, schedule=target_sched, save=True)` | Sao chép `room_id`, `start`, bỏ qua `id` và `schedule`, gọi `save()` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-125-BB-04 | fields: P3; schedule: P1; save: P2 | `fields=[room, end]` | `copy_slot(slot, schedule=target_sched, save=False)` | Sao chép `room_id`, `end`, giữ `schedule=target_sched`, không gọi `save()` | Đúng như kết quả mong đợi | Pass |
