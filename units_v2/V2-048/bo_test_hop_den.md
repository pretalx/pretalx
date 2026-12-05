# Kiểm thử Hộp đen hợp nhất — V2-048 (`find_slots`)

- **File nguồn:** `src/pretalx/common/components.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_048_find_slots.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Nodelist | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | độ dài `nodelist` (0, 1, 2); độ dài `node.child_nodelists` (0, 1, 2) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Nodelist | P1: rỗng []; P2: chứa SlotNode trực tiếp; P3: chứa ComponentNode (kể cả chứa SlotNode bên trong — phải bỏ qua); P4: chứa node thường có child_nodelists trỏ tới danh sách con chứa SlotNode; P5: chứa node thường có child_nodelists trỏ tới thuộc tính None/rỗng hoặc child_nodelists=[] | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
