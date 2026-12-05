# V2-248 · `prompt_nonempty` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/init.py` (dòng 29–33)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_248_prompt_nonempty.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `dữ liệu nhập từ `input()``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``prompt``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `dữ liệu nhập từ `input()`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lần lặp `while`: 0 lần (hợp lệ ngay), 1 lần (rỗng 1 lần), 2 lần (rỗng 2 lần); độ dài chuỗi sau `.strip()`: 0 vs 1 ký tự | Xét biên mạnh (OFAT) |
| ``prompt`` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-248-BB-05 | Biên | Số lần lặp `while` = 0; độ dài chuỗi nhập = 1 ký tự (min hợp lệ) | Giả lập `builtins.input` trả về `["a"]` | `prompt_nonempty("P: ")` | Trả về `"a"`, gọi `input` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-248-BB-06 | Cận biên | Số lần lặp `while` = 1 (lần đầu rỗng 0 ký tự, lần 2 dài 1 ký tự) | Giả lập `builtins.input` trả về `["", "a"]` | `prompt_nonempty("P: ")` | Trả về `"a"`, gọi `input` 2 lần | Đúng như kết quả mong đợi | Pass |
| V2-248-BB-07 | Cận biên | Số lần lặp `while` = 2 (rỗng 2 lần liên tiếp rồi hợp lệ) | Giả lập `builtins.input` trả về `["", "", "a"]` | `prompt_nonempty("P: ")` | Trả về `"a"`, gọi `input` 3 lần | Đúng như kết quả mong đợi | Pass |
