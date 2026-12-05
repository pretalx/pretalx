# V2-094 · `ScheduleData.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/interfaces/exporters.py` (dòng 34–50)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_094_ScheduleData___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``with_tags``, ``with_accepted``, ``with_breaks``, ``talks_filter``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `with_tags` | P1: `None` (không gán lên instance); P2: khác `None` (`True` hoặc `False`, gán `self.with_tags`) | — | không có biên số – chỉ phân hoạch |
| `with_accepted` | P1: `None` (không gán lên instance); P2: khác `None` (`True` hoặc `False`, gán `self.with_accepted`) | — | không có biên số – chỉ phân hoạch |
| `with_breaks` | P1: `None` (không gán lên instance); P2: khác `None` (`True` hoặc `False`, gán `self.with_breaks`) | — | không có biên số – chỉ phân hoạch |
| `talks_filter` | P1: `None` (không gán lên instance); P2: khác `None` (vd. `{"track": 1}` hoặc `{}`, gán `self.talks_filter`) | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-094-BB-01 | `with_tags`: P1; `with_accepted`: P1; `with_breaks`: P1; `talks_filter`: P1 | Stub `BaseExporter.__init__` | `ScheduleData(schedule)` | Gọi `super().__init__(schedule)`, không ghi đè bất kỳ thuộc tính nào vào `instance.__dict__` | Đúng như kết quả mong đợi | Pass |
| V2-094-BB-02 | `with_tags`: P2 (`True`); `with_accepted`: P2 (`True`); `with_breaks`: P2 (`True`); `talks_filter`: P2 (`{"track": 1}`) | Stub `BaseExporter.__init__` | `ScheduleData(schedule, with_accepted=True, with_breaks=True, talks_filter={"track": 1}, with_tags=True)` | Gọi `super().__init__(schedule)`, cả 4 thuộc tính đều được gán đúng giá trị trên instance | Đúng như kết quả mong đợi | Pass |
| V2-094-BB-03 | `with_tags`: P2 (`False`); `with_accepted`: P2 (`False`); `with_breaks`: P2 (`False`); `talks_filter`: P2 (`{}`) | Giá trị falsy nhưng khác `None` | `ScheduleData(schedule, with_accepted=False, with_breaks=False, talks_filter={}, with_tags=False)` | Cả 4 thuộc tính vẫn được gán (`False`, `False`, `{}`, `False`) do kiểm tra `is not None` | Đúng như kết quả mong đợi | Pass |
| V2-094-BB-04 | Hỗn hợp: `with_tags`: P2 (`True`), `with_accepted`: P1 (`None`), `with_breaks`: P2 (`False`), `talks_filter`: P1 (`None`) | Stub `BaseExporter.__init__` | `ScheduleData(schedule, with_breaks=False, with_tags=True)` | Chỉ gán `with_tags=True` và `with_breaks=False` vào `instance.__dict__`; không ghi đè `with_accepted`, `talks_filter` | Đúng như kết quả mong đợi | Pass |
