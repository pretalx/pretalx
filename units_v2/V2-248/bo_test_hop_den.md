# Kiểm thử Hộp đen hợp nhất — V2-248 (`prompt_nonempty`)

- **File nguồn:** `src/pretalx/common/management/commands/init.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_248_prompt_nonempty.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Độ dài chuỗi nhập từ input() | Độ dài chuỗi (bước nhảy 1 ký tự) | 17 ký tự ("admin@example.com") | 0 ký tự (rỗng, không thể < 0, yêu cầu nhập lại), 1 ký tự ("a", biên tối thiểu hợp lệ), 2 ký tự ("ab", cận biên trên) |
| Số lần nhập rỗng liên tiếp từ input() | Số nguyên (bước nhảy 1) | 1 lần | 0 lần (hợp lệ ngay, không thể < 0), 1 lần (rỗng 1 lần), 2 lần (rỗng 2 lần) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Chuỗi nhắc (prompt).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Chuỗi nhắc (prompt) | P1: chuỗi không rỗng (vd "Email: "); P2: chuỗi rỗng "" | không có |
| Độ dài chuỗi nhập từ input() | P1: >= 1 ký tự sau .strip() ngay lần đầu → trả về chuỗi đã .strip(); P2: 0 ký tự sau .strip() ở lần đầu, lần sau >= 1 ký tự → nhắc lại rồi trả về | P3: lần đầu rỗng, lần nhập lại chỉ gồm khoảng trắng "   " (NGHI LỖI: dòng 32 thiếu .strip()) |
| Số lần nhập rỗng liên tiếp từ input() | P1: 0 lần (hợp lệ ngay); P2: >= 1 lần rỗng rồi nhập hợp lệ | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-248-BB-01` | Phân hoạch | prompt: P1; độ dài chuỗi: P1; số lần rỗng: P1 | Giả lập builtins.input trả về "  admin@example.com  " | prompt_nonempty("Email: ") | Trả về "admin@example.com", gọi input đúng 1 lần với "Email: " | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-02` | Phân hoạch | prompt: P2; độ dài chuỗi: P1; số lần rỗng: P1 | Giả lập builtins.input trả về "ok" | prompt_nonempty("") | Trả về "ok", gọi input đúng 1 lần với "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-03` | Phân hoạch | prompt: P1; độ dài chuỗi: P2; số lần rỗng: P2 | Giả lập builtins.input trả về lần lượt ["   ", "pretalx"] | prompt_nonempty("Name: ") | Trả về "pretalx", gọi input 2 lần (lần 2 với chuỗi nhắc bắt buộc) | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-04` | Phân hoạch | prompt: P1; độ dài chuỗi: P3 | Giả lập builtins.input trả về lần lượt ["", "   ", "valid"] | prompt_nonempty("Name: ") | Mong đợi bỏ qua "   " và trả về "valid"; thực tế dòng 32 thiếu .strip() nên trả về "   " [NGHI LỖI] | XFAIL (NGHI LỖI: dòng 32 thiếu .strip() khi nhập lại nên chuỗi chỉ gồm khoảng trắng vẫn thoát vòng lặp) | **XFAIL** |
| `V2-248-BB-05` | Biên | Số lần nhập rỗng = 0 (min, không thể < 0); độ dài chuỗi = 1 ký tự (biên hợp lệ) | Giả lập builtins.input trả về ["a"] | prompt_nonempty("P: ") | Trả về "a", gọi input 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-06` | Cận biên | Số lần nhập rỗng = 1 (lần đầu rỗng 0 ký tự; lần 2 dài 1 ký tự) | Giả lập builtins.input trả về ["", "a"] | prompt_nonempty("P: ") | Trả về "a", gọi input 2 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-07` | Cận biên | Số lần nhập rỗng = 2 (rỗng 2 lần liên tiếp rồi hợp lệ) | Giả lập builtins.input trả về ["", "", "a"] | prompt_nonempty("P: ") | Trả về "a", gọi input 3 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-08` | Cận biên | Độ dài chuỗi = 2 ký tự (cận biên trên của 1 ký tự) | Giả lập builtins.input trả về ["ab"] | prompt_nonempty("P: ") | Trả về "ab", gọi input 1 lần | Đúng như kết quả mong đợi | **Pass** |
