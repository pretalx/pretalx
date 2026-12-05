# Kiểm thử Hộp đen hợp nhất — V2-249 (`Command.handle`)

- **File nguồn:** `src/pretalx/common/management/commands/sendtestemail.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_249_Command_handle.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Options["email"] | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số phần tử `options["email"]` (vòng lặp `for`): 0 phần tử (min), 1 phần tử (min+1), 2 phần tử |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Options["email"] | P1: danh sách rỗng [] → không gửi email; P2: danh sách có >= 1 địa chỉ, gửi thành công → ghi stdout (SUCCESS); P3: gặp OSError khi gửi → ghi stderr (ERROR); P4: gặp smtplib.SMTPException khi gửi → ghi stderr (ERROR) | P5: options thiếu khóa "email" → KeyError |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-249-BB-01` | Phân hoạch | options["email"]: P1 | Stub self (stdout, stderr, style), stub task_send_transient.apply | handle(email=[]) | Không gọi apply, stdout và stderr rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-02` | Phân hoạch | options["email"]: P2 | Stub task_send_transient.apply thành công | handle(email=["a@example.com"]) | Gọi apply với to=["a@example.com"], html=None; ghi "Test email sent to a@example.com" ra stdout; stderr rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-03` | Phân hoạch | options["email"]: P3 | Stub task_send_transient.apply ném OSError("conn refused") | handle(email=["a@example.com"]) | Không văng lỗi; ghi "Failed to send test email to a@example.com: conn refused" ra stderr; stdout rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-04` | Phân hoạch | options["email"]: P4 | Stub task_send_transient.apply ném smtplib.SMTPException("smtp down") | handle(email=["b@example.com"]) | Không văng lỗi; ghi "Failed to send test email to b@example.com: smtp down" ra stderr; stdout rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-05` | Phân hoạch | options["email"]: P5 (Invalid) | Stub self | handle() (thiếu khóa "email") | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-06` | Biên | len(options["email"]) = 0 (vòng lặp 0 lần, min) | Stub self và task_send_transient.apply | handle(email=[]) | 0 lần gọi apply, 0 dòng ghi ra stdout | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-07` | Cận biên | len(options["email"]) = 1 (vòng lặp 1 lần, min+1) | Stub self và task_send_transient.apply | handle(email=["u1@example.com"]) | 1 lần gọi apply, 1 dòng ghi ra stdout | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-08` | Cận biên | len(options["email"]) = 2 (vòng lặp 2 lần) | Stub self và task_send_transient.apply | handle(email=["u1@example.com", "u2@example.com"]) | 2 lần gọi apply, 2 dòng ghi ra stdout theo đúng thứ tự | Đúng như kết quả mong đợi | **Pass** |
