# Kiểm thử Hộp đen hợp nhất — V2-248 (`prompt_nonempty`)

- **File nguồn:** `src/pretalx/common/management/commands/init.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_248_prompt_nonempty.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Dữ liệu nhập từ input() | Độ dài chuỗi (bước nhảy 1 ký tự) | chuỗi hợp lệ giữa miền | số lần lặp while: 0 lần (hợp lệ ngay), 1 lần (rỗng 1 lần), 2 lần (rỗng 2 lần); độ dài chuỗi sau .strip(): 0 vs 1 ký tự |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Prompt.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Prompt | P1: chuỗi không rỗng (vd "Email: "); P2: chuỗi rỗng "" | không có |
| Dữ liệu nhập từ input() | P1: lần đầu không rỗng (có hoặc không có khoảng trắng hai đầu) → trả về chuỗi đã .strip(); P2: lần đầu rỗng/chỉ khoảng trắng, lần sau không rỗng → nhắc lại rồi trả về | P3: lần đầu rỗng, lần nhập lại chỉ gồm khoảng trắng "   " (NGHI LỖI: dòng 32 thiếu .strip()) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-248-BB-01` | Phân hoạch | prompt: P1; input(): P1 | Giả lập builtins.input trả về "  admin@example.com  " | prompt_nonempty("Email: ") | Trả về "admin@example.com", gọi input đúng 1 lần với "Email: " | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-02` | Phân hoạch | prompt: P2; input(): P1 | Giả lập builtins.input trả về "ok" | prompt_nonempty("") | Trả về "ok", gọi input đúng 1 lần với "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-03` | Phân hoạch | prompt: P1; input(): P2 | Giả lập builtins.input trả về lần lượt ["   ", "pretalx"] | prompt_nonempty("Name: ") | Trả về "pretalx", gọi input 2 lần (lần 2 với chuỗi nhắc bắt buộc) | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-04` | Phân hoạch | prompt: P1; input(): P3 | Giả lập builtins.input trả về lần lượt ["", "   ", "valid"] | prompt_nonempty("Name: ") | Mong đợi bỏ qua "   " và trả về "valid"; thực tế dòng 32 thiếu .strip() nên trả về "   " [NGHI LỖI] | XFAIL (NGHI LỖI: dòng 32 thiếu .strip() khi nhập lại nên chuỗi chỉ gồm khoảng trắng vẫn thoát vòng lặp) | **XFAIL** |
| `V2-248-BB-05` | Biên | Số lần lặp while = 0; độ dài chuỗi nhập = 1 ký tự (min hợp lệ) | Giả lập builtins.input trả về ["a"] | prompt_nonempty("P: ") | Trả về "a", gọi input 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-06` | Cận biên | Số lần lặp while = 1 (lần đầu rỗng 0 ký tự; lần 2 dài 1 ký tự) | Giả lập builtins.input trả về ["", "a"] | prompt_nonempty("P: ") | Trả về "a", gọi input 2 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-07` | Cận biên | Số lần lặp while = 2 (rỗng 2 lần liên tiếp rồi hợp lệ) | Giả lập builtins.input trả về ["", "", "a"] | prompt_nonempty("P: ") | Trả về "a", gọi input 3 lần | Đúng như kết quả mong đợi | **Pass** |
