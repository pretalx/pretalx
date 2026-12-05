# V2-249 · `Command.handle` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/sendtestemail.py` (dòng 21–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_249_Command_handle.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``options["email"]``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``options["email"]`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `options["email"]` (vòng lặp `for`): 0 phần tử (min), 1 phần tử (min+1), 2 phần tử | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-249-BB-06 | Biên | `len(options["email"]) = 0` (vòng lặp 0 lần, min) | Stub `self` và `task_send_transient.apply` | `handle(email=[])` | 0 lần gọi `apply`, 0 dòng ghi ra `stdout` | Đúng như kết quả mong đợi | Pass |
| V2-249-BB-07 | Cận biên | `len(options["email"]) = 1` (vòng lặp 1 lần, min+1) | Stub `self` và `task_send_transient.apply` | `handle(email=["u1@example.com"])` | 1 lần gọi `apply`, 1 dòng ghi ra `stdout` | Đúng như kết quả mong đợi | Pass |
| V2-249-BB-08 | Cận biên | `len(options["email"]) = 2` (vòng lặp 2 lần) | Stub `self` và `task_send_transient.apply` | `handle(email=["u1@example.com", "u2@example.com"])` | 2 lần gọi `apply`, 2 dòng ghi ra `stdout` theo đúng thứ tự | Đúng như kết quả mong đợi | Pass |
