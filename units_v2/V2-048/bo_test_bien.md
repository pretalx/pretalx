# V2-048 · `find_slots` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/components.py` (dòng 79–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_048_find_slots.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``nodelist``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``nodelist`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `nodelist` (0, 1, 2); độ dài `node.child_nodelists` (0, 1, 2) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-048-BB-06 | Biên | `nodelist` độ dài 0 (`[]`) | — | `nodelist=[]` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-07 | Cận biên | `nodelist` độ dài 1 | `s1` là `SlotNode` | `nodelist=[s1]` | `[s1]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-08 | Cận biên | `nodelist` độ dài 2 | `s1, s2` là `SlotNode` | `nodelist=[s1, s2]` | `[s1, s2]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-09 | Biên | `node.child_nodelists` độ dài 0 (`()`) | `node` thường có `child_nodelists=()` | `nodelist=[node]` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-10 | Cận biên | `node.child_nodelists` độ dài 1 | `node` thường có `child_nodelists=("a",)`, `a=[s1]` | `nodelist=[node]` | `[s1]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-11 | Cận biên | `node.child_nodelists` độ dài 2 | `node` thường có `child_nodelists=("a", "b")`, `a=[s1]`, `b=[s2]` | `nodelist=[node]` | `[s1, s2]` | Đúng như kết quả mong đợi | Pass |
