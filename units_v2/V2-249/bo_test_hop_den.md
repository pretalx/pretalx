# Bộ kiểm thử Hộp đen hợp nhất — V2-249 (`Command.handle`)

- **File nguồn:** `src/pretalx/common/management/commands/sendtestemail.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_249_Command_handle.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `options["email"]` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `options["email"]` (vòng lặp `for`): 0 phần tử (min), 1 phần tử (min+1), 2 phần tử.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `options["email"]` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng [] → không gửi email; P2: danh sách có >= 1 địa chỉ, gửi thành công → ghi stdout (SUCCESS); P3: gặp OSError khi gửi → ghi stderr (ERROR); P4: gặp smtplib.SMTPException khi gửi → ghi stderr (ERROR) | P5: options thiếu khóa "email" → KeyError | số phần tử `options["email"]` (vòng lặp `for`): 0 phần tử (min), 1 phần tử (min+1), 2 phần tử |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-249-BB-01` | Phân hoạch | options["email"]: P1 | Stub self (stdout, stderr, style), stub task_send_transient.apply | handle(email=[]) | Không gọi apply, stdout và stderr rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-02` | Phân hoạch | options["email"]: P2 | Stub task_send_transient.apply thành công | handle(email=["a@example.com"]) | Gọi apply với to=["a@example.com"], html=None; ghi "Test email sent to a@example.com" ra stdout; stderr rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-03` | Phân hoạch | options["email"]: P3 | Stub task_send_transient.apply ném OSError("conn refused") | handle(email=["a@example.com"]) | Không văng lỗi; ghi "Failed to send test email to a@example.com: conn refused" ra stderr; stdout rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-04` | Phân hoạch | options["email"]: P4 | Stub task_send_transient.apply ném smtplib.SMTPException("smtp down") | handle(email=["b@example.com"]) | Không văng lỗi; ghi "Failed to send test email to b@example.com: smtp down" ra stderr; stdout rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-05` | Phân hoạch | options["email"]: P5 (Invalid) | Stub self | handle() (thiếu khóa "email") | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-06` | Biên | len(options["email"]) = 0 (vòng lặp 0 lần, min) | Stub self và task_send_transient.apply | handle(email=[]) | 0 lần gọi apply, 0 dòng ghi ra stdout | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-07` | Cận biên | len(options["email"]) = 1 (vòng lặp 1 lần, min+1) | Stub self và task_send_transient.apply | handle(email=["u1@example.com"]) | 1 lần gọi apply, 1 dòng ghi ra stdout | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-08` | Cận biên | len(options["email"]) = 2 (vòng lặp 2 lần) | Stub self và task_send_transient.apply | handle(email=["u1@example.com", "u2@example.com"]) | 2 lần gọi apply, 2 dòng ghi ra stdout theo đúng thứ tự | Đúng như kết quả mong đợi | **Pass** |
