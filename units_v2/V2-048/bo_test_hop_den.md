# Bộ kiểm thử Hộp đen hợp nhất — V2-048 (`find_slots`)

- **File nguồn:** `src/pretalx/common/components.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_048_find_slots.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `nodelist` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `nodelist` (0, 1, 2); độ dài `node.child_nodelists` (0, 1, 2).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `nodelist` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng []; P2: chứa SlotNode trực tiếp; P3: chứa ComponentNode (kể cả chứa SlotNode bên trong — phải bỏ qua); P4: chứa node thường có child_nodelists trỏ tới danh sách con chứa SlotNode; P5: chứa node thường có child_nodelists trỏ tới thuộc tính None/rỗng hoặc child_nodelists=[] | — | độ dài `nodelist` (0, 1, 2); độ dài `node.child_nodelists` (0, 1, 2) |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-048-BB-01` | Phân hoạch | nodelist: P1 | — | nodelist=[] | :[ ] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-02` | Phân hoạch | nodelist: P2 | s1 là SlotNode | nodelist=[s1] | [s1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-03` | Phân hoạch | nodelist: P3 | comp là ComponentNode có nodelist=[inner_slot] | nodelist=[comp] | [] (không duyệt vào ComponentNode) | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-04` | Phân hoạch | nodelist: P4 | wrapper là node thường có child_nodelists=("nodelist_true",) với nodelist_true=[s_nested] | nodelist=[wrapper] | [s_nested] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-05` | Phân hoạch | nodelist: P5 | wrapper là node thường có child_nodelists=("missing", "empty") với empty=[] | nodelist=[wrapper] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-06` | Biên | nodelist độ dài 0 ([]) | — | nodelist=[] | :[ ] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-07` | Cận biên | nodelist độ dài 1 | s1 là SlotNode | nodelist=[s1] | [s1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-08` | Cận biên | nodelist độ dài 2 | s1, s2 là SlotNode | nodelist=[s1, s2] | [s1, s2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-09` | Biên | node.child_nodelists độ dài 0 (()) | node thường có child_nodelists=() | nodelist=[node] | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-10` | Cận biên | node.child_nodelists độ dài 1 | node thường có child_nodelists=("a",), a=[s1] | nodelist=[node] | [s1] | Đúng như kết quả mong đợi | **Pass** |
| `V2-048-BB-11` | Cận biên | node.child_nodelists độ dài 2 | node thường có child_nodelists=("a", "b"), a=[s1], b=[s2] | nodelist=[node] | [s1, s2] | Đúng như kết quả mong đợi | **Pass** |
