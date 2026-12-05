# V2-249 · `Command.handle` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/management/commands/sendtestemail.py` (dòng 21–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_249_Command_handle.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``options["email"]``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``options["email"]``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `options["email"]` | P1: danh sách rỗng `[]` → không gửi email; P2: danh sách có ≥ 1 địa chỉ, gửi thành công → ghi `stdout` (`SUCCESS`); P3: gặp `OSError` khi gửi → ghi `stderr` (`ERROR`); P4: gặp `smtplib.SMTPException` khi gửi → ghi `stderr` (`ERROR`) | P5: `options` thiếu khóa `"email"` → `KeyError` | số phần tử `options["email"]` (vòng lặp `for`): 0 phần tử (min), 1 phần tử (min+1), 2 phần tử |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-249-BB-01 | `options["email"]`: P1 | Stub `self` (`stdout`, `stderr`, `style`), stub `task_send_transient.apply` | `handle(email=[])` | Không gọi `apply`, `stdout` và `stderr` rỗng | Đúng như kết quả mong đợi | Pass |
| V2-249-BB-02 | `options["email"]`: P2 | Stub `task_send_transient.apply` thành công | `handle(email=["a@example.com"])` | Gọi `apply` với `to=["a@example.com"]`, `html=None`; ghi `"Test email sent to a@example.com"` ra `stdout`; `stderr` rỗng | Đúng như kết quả mong đợi | Pass |
| V2-249-BB-03 | `options["email"]`: P3 | Stub `task_send_transient.apply` ném `OSError("conn refused")` | `handle(email=["a@example.com"])` | Không văng lỗi; ghi `"Failed to send test email to a@example.com: conn refused"` ra `stderr`; `stdout` rỗng | Đúng như kết quả mong đợi | Pass |
| V2-249-BB-04 | `options["email"]`: P4 | Stub `task_send_transient.apply` ném `smtplib.SMTPException("smtp down")` | `handle(email=["b@example.com"])` | Không văng lỗi; ghi `"Failed to send test email to b@example.com: smtp down"` ra `stderr`; `stdout` rỗng | Đúng như kết quả mong đợi | Pass |
| V2-249-BB-05 | `options["email"]`: P5 (Invalid) | Stub `self` | `handle()` (thiếu khóa `"email"`) | Ném `KeyError` | Đúng như kết quả mong đợi | Pass |
