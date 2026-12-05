# V2-317 · `SubmissionValuesMixin.column_prefetches` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 116–129)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_317_SubmissionValuesMixin_column_prefetches.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `columns`, `self.event`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`columns`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| columns | P1: không chứa `"tags"`, `"resources"` và không giao `slot_columns`; P2: chứa `"tags"`/`"resources"`, không giao `slot_columns`; P3: giao `slot_columns` khác rỗng (không chứa `"tags"`/`"resources"`); P4: chứa cả `"tags"`/`"resources"` và giao `slot_columns` | không có phân hoạch lỗi kiểu với đầu vào là `set[str]` | số cột `len(columns)` = 0, 1; số cột thuộc `slot_columns` = 0, 1, 2 |
| self.event | P1: `event` khác `None` (truthy); P2: `event = None` (falsy) | không có phân hoạch không hợp lệ | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-317-BB-01 | columns: P1; self.event: P1 | `self.event = event` | `column_prefetches({"title", "state"})` | `[]`, không gọi `current_slots_prefetch` | Đúng như kết quả mong đợi | Pass |
| V2-317-BB-02 | columns: P2; self.event: P1 | `self.event = event` | `column_prefetches({"tags", "resources"})` | `["tags", "resources"]`, không gọi `current_slots_prefetch` | Đúng như kết quả mong đợi | Pass |
| V2-317-BB-03 | columns: P3; self.event: P1 | `self.event = event`; stub `current_slots_prefetch(event) -> slot_pf` | `column_prefetches({"room"})` | `[slot_pf]` | Đúng như kết quả mong đợi | Pass |
| V2-317-BB-04 | columns: P4; self.event: P1 | `self.event = event`; stub `current_slots_prefetch(event) -> slot_pf` | `column_prefetches({"tags", "start_time"})` | `["tags", slot_pf]` | Đúng như kết quả mong đợi | Pass |
| V2-317-BB-05 | columns: P3; self.event: P2 | `self.event = None` | `column_prefetches({"room", "end"})` | `[]`, không gọi `current_slots_prefetch` | Đúng như kết quả mong đợi | Pass |
