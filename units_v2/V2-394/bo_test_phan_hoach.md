# V2-394 · `Submission.does_accept_feedback` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 598–602)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_394_Submission_does_accept_feedback.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.slot.start``, ``self.slot``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.slot.start``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.slot` | P1: `None`; P2: đối tượng `slot` hợp lệ | | không có biên số – chỉ phân hoạch |
| `self.slot.start` | P1: `None`; P2: `datetime < now()` (quá khứ); P3: `datetime >= now()` (hiện tại / tương lai) | | `slot.start == now()`, `now() - 1s`, `now() + 1s` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-394-BB-01 | `slot`: P1 | `now() = 2026-06-01 12:00:00` | `slot=None` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-394-BB-02 | `slot`: P2; `slot.start`: P1 | `now() = 2026-06-01 12:00:00` | `slot.start=None` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-394-BB-03 | `slot`: P2; `slot.start`: P2 | `now() = 2026-06-01 12:00:00` | `slot.start=2026-06-01 10:00:00` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-394-BB-04 | `slot`: P2; `slot.start`: P3 | `now() = 2026-06-01 12:00:00` | `slot.start=2026-06-01 14:00:00` | `False` | Đúng như kết quả mong đợi | Pass |
