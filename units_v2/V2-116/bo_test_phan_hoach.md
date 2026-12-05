# V2-116 · `collect_signal` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/context_processors.py` (dòng 13–20)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_116_collect_signal.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``signal` (kết quả `send_robust(**kwargs)`)`, ``kwargs``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``signal` (kết quả `send_robust(**kwargs)`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `signal` (kết quả `send_robust(**kwargs)`) | P1: danh sách rỗng `[]`; P2: chứa `response` là giá trị đơn không phải `Exception` và không phải `list`; P3: chứa `response` là `list` (gồm phần tử thường và/hoặc `Exception`); P4: chứa `response` là `Exception` đơn lẻ | — | số phần tử `send_robust`: 0, 1, 2; độ dài `response` khi là `list`: 0, 1, 2 |
| `kwargs` | P1: `dict` rỗng `{}` hoặc có đối số hợp lệ | P2: không phải mapping (vd `None`) → `TypeError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-116-BB-01 | signal: P1; kwargs: P1 | signal.send_robust trả về `[]` | `collect_signal(signal, {})` | Trả về `[]` và chuyển tiếp `kwargs` cho `send_robust` | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-02 | signal: P2; kwargs: P1 | signal.send_robust trả về `[("r1", {"label": "A"}), ("r2", "item")]` | `collect_signal(signal, {"sender": "ev"})` | Trả về `[{"label": "A"}, "item"]` và nhận `sender="ev"` | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-03 | signal: P3; kwargs: P1 | signal.send_robust trả về `[("r1", ["a", ValueError("err"), "b"])]` | `collect_signal(signal, {})` | Trả về `["a", "b"]` (lọc bỏ `ValueError`) | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-04 | signal: P4; kwargs: P1 | signal.send_robust trả về `[("r1", RuntimeError("boom"))]` | `collect_signal(signal, {})` | Trả về `[]` (bỏ qua `RuntimeError`) | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-05 | signal: P2 + P3 + P4; kwargs: P1 | signal.send_robust trả về hỗn hợp: giá trị đơn, `list` có `Exception`, và `Exception` đơn | `collect_signal(signal, {"k": 1})` | Trả về các giá trị hợp lệ theo đúng thứ tự, bỏ qua mọi `Exception` | Đúng như kết quả mong đợi | Pass |
| V2-116-BB-06 | signal: P1; kwargs: P2 | signal hợp lệ | `collect_signal(signal, None)` | Ném `TypeError` khi giải nén `**kwargs` | Đúng như kết quả mong đợi | Pass |
