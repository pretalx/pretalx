# V2-048 · `find_slots` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/components.py` (dòng 79–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_048_find_slots.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``nodelist``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``nodelist``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `nodelist` | P1: rỗng `[]`; P2: chứa `SlotNode` trực tiếp; P3: chứa `ComponentNode` (kể cả chứa `SlotNode` bên trong — phải bỏ qua); P4: chứa node thường có `child_nodelists` trỏ tới danh sách con chứa `SlotNode`; P5: chứa node thường có `child_nodelists` trỏ tới thuộc tính `None`/rỗng hoặc `child_nodelists=[]` | — | độ dài `nodelist` (0, 1, 2); độ dài `node.child_nodelists` (0, 1, 2) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-048-BB-01 | nodelist: P1 | — | `nodelist=[]` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-02 | nodelist: P2 | `s1` là `SlotNode` | `nodelist=[s1]` | `[s1]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-03 | nodelist: P3 | `comp` là `ComponentNode` có `nodelist=[inner_slot]` | `nodelist=[comp]` | `[]` (không duyệt vào `ComponentNode`) | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-04 | nodelist: P4 | `wrapper` là node thường có `child_nodelists=("nodelist_true",)` với `nodelist_true=[s_nested]` | `nodelist=[wrapper]` | `[s_nested]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-05 | nodelist: P5 | `wrapper` là node thường có `child_nodelists=("missing", "empty")` với `empty=[]` | `nodelist=[wrapper]` | `[]` | Đúng như kết quả mong đợi | Pass |
