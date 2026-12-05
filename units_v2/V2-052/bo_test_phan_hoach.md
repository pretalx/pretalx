# V2-052 · `Command.build_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 54–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_052_Command_build_event.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``User.objects.filter(is_administrator=True)``, ``self.fake.random_int(min=2, max=5)``, ``end_stage``, ``slug``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``User.objects.filter(is_administrator=True)``, ``self.fake.random_int(min=2, max=5)``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `User.objects.filter(is_administrator=True)` | P1: có ≥ 1 administrator → tạo event | P2: rỗng (0 administrator) → ghi lỗi ra `stdout` và trả về `None` | số lượng admin: 0 vs 1 |
| `end_stage` | P1: `"cfp"` (`+35d`, `state="open"`); P2: `"review"` (`+25d`, `state="closed"`); P3: `"over"` (`-10d`, `state="closed"`); P4: `"schedule"` / giá trị khác (`-1d`, `state="closed"`) | — | không có biên (`Enum`-like) |
| `slug` | P1: chuỗi hợp lệ dùng tạo `event.slug` và `organiser.slug = f"{slug}org"` | — | không có biên |
| `self.fake.random_int(min=2, max=5)` | P1: giá trị nguyên trong `[2, 5]` | — | số track: 2 (min), 3 (min+1), 4 (max-1), 5 (max) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-052-BB-01 | administrators: P2 | Không có user admin nào | `end_stage="cfp", slug="demo"` | Trả về `None`, ghi thông báo lỗi chứa `"init"` vào `stdout` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-02 | administrators: P1; end_stage: P1 | Có 1 admin, `now=2026-06-15`, `DEBUG=True` | `end_stage="cfp", slug="demo"` | `date_from=2026-07-20`, `date_to=2026-07-22`, `cfp.headline="DemoCon submissions are open!"`, `primary_color=None`, gọi `build_room()` 2 lần | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-03 | administrators: P1; end_stage: P2 | Có 1 admin, `now=2026-06-15`, `DEBUG=False` | `end_stage="review", slug="rev"` | `date_from=2026-07-10`, `cfp.headline="DemoCon submissions are closed!"`, `primary_color="#123456"` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-04 | administrators: P1; end_stage: P3 | Có 1 admin, `now=2026-06-15` | `end_stage="over", slug="old"` | `date_from=2026-06-05`, `cfp.headline` chứa `"closed"` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-05 | administrators: P1; end_stage: P4 | Có 1 admin, `now=2026-06-15` | `end_stage="schedule", slug="sch"` | `date_from=2026-06-14`, `cfp.headline` chứa `"closed"`, `organiser.slug="schorg"` | Đúng như kết quả mong đợi | Pass |
