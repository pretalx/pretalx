# V2-374 · `apply_signup_capacity_defaults` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/release.py` (dòng 118–142)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_374_apply_signup_capacity_defaults.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``schedule``, ``user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `schedule` | P1: đối tượng `schedule` hợp lệ có `event.get_feature_flag("attendee_signup") == True`; P2: đối tượng `schedule` hợp lệ có `event.get_feature_flag("attendee_signup") == False` | P3: `schedule=None` → `AttributeError` | không có biên số – chỉ phân hoạch |
| `user` | P1: `None` (mặc định); P2: đối tượng `user` hợp lệ | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-374-BB-01 | schedule: P2 (`attendee_signup=False`); user: P1 | Stub `Submission.objects.filter`, `annotate_requires_signup`, `apply_signup_capacity_changes` | `apply_signup_capacity_defaults(schedule_flag_off, user=None)` | Trả về `None`, không truy vấn `Submission` và không gọi `apply_signup_capacity_changes` | Đúng như kết quả mong đợi | Pass |
| V2-374-BB-02 | schedule: P1 (`attendee_signup=True`); user: P1 (`None`) | Stub queryset trả về `[sub1(room_capacity=50)]`, stub `apply_signup_capacity_changes` | `apply_signup_capacity_defaults(schedule_flag_on, user=None)` | Gọi `apply_signup_capacity_changes(schedule.event, [(sub1, 50)], user=None)` | Đúng như kết quả mong đợi | Pass |
| V2-374-BB-03 | schedule: P1 (`attendee_signup=True`); user: P2 (`user`) | Stub queryset trả về `[sub1(room_capacity=30), sub2(room_capacity=80)]` | `apply_signup_capacity_defaults(schedule_flag_on, user=user)` | Gọi `apply_signup_capacity_changes(schedule.event, [(sub1, 30), (sub2, 80)], user=user)` | Đúng như kết quả mong đợi | Pass |
| V2-374-BB-04 | schedule: P3 (`None`); user: P1 | — | `apply_signup_capacity_defaults(None)` | Ném `AttributeError` | Đúng như kết quả mong đợi | Pass |
