# Bộ kiểm thử Hộp đen hợp nhất — V2-248 (`prompt_nonempty`)

- **File nguồn:** `src/pretalx/common/management/commands/init.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_248_prompt_nonempty.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `dữ liệu nhập từ input()` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: số lần lặp while: 0 lần (hợp lệ ngay), 1 lần (rỗng 1 lần), 2 lần (rỗng 2 lần); độ dài chuỗi sau .strip(): 0 vs 1 ký tự.
  - `dữ liệu nhập từ `input()`` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lần lặp `while`: 0 lần (hợp lệ ngay), 1 lần (rỗng 1 lần), 2 lần (rỗng 2 lần); độ dài chuỗi sau `.strip()`: 0 vs 1 ký tự.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `prompt`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `prompt` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: chuỗi không rỗng (vd "Email: "); P2: chuỗi rỗng "" | không có | Không có biên số – chỉ phân hoạch |
| `dữ liệu nhập từ input()` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: lần đầu không rỗng (có hoặc không có khoảng trắng hai đầu) → trả về chuỗi đã .strip(); P2: lần đầu rỗng/chỉ khoảng trắng, lần sau không rỗng → nhắc lại rồi trả về | P3: lần đầu rỗng, lần nhập lại chỉ gồm khoảng trắng "   " (NGHI LỖI: dòng 32 thiếu .strip()) | số lần lặp while: 0 lần (hợp lệ ngay), 1 lần (rỗng 1 lần), 2 lần (rỗng 2 lần); độ dài chuỗi sau .strip(): 0 vs 1 ký tự |
| `dữ liệu nhập từ `input()`` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số lần lặp `while`: 0 lần (hợp lệ ngay), 1 lần (rỗng 1 lần), 2 lần (rỗng 2 lần); độ dài chuỗi sau `.strip()`: 0 vs 1 ký tự |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-248-BB-01` | Phân hoạch | prompt: P1; input(): P1 | Giả lập builtins.input trả về "  admin@example.com  " | prompt_nonempty("Email: ") | Trả về "admin@example.com", gọi input đúng 1 lần với "Email: " | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-02` | Phân hoạch | prompt: P2; input(): P1 | Giả lập builtins.input trả về "ok" | prompt_nonempty("") | Trả về "ok", gọi input đúng 1 lần với "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-03` | Phân hoạch | prompt: P1; input(): P2 | Giả lập builtins.input trả về lần lượt ["   ", "pretalx"] | prompt_nonempty("Name: ") | Trả về "pretalx", gọi input 2 lần (lần 2 với chuỗi nhắc bắt buộc) | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-04` | Phân hoạch | prompt: P1; input(): P3 | Giả lập builtins.input trả về lần lượt ["", "   ", "valid"] | prompt_nonempty("Name: ") | Mong đợi bỏ qua "   " và trả về "valid"; thực tế dòng 32 thiếu .strip() nên trả về "   " [NGHI LỖI] | XFAIL (NGHI LỖI: dòng 32 thiếu .strip() khi nhập lại nên chuỗi chỉ gồm khoảng trắng vẫn thoát vòng lặp) | **XFAIL** |
| `V2-248-BB-05` | Biên | Số lần lặp while = 0; độ dài chuỗi nhập = 1 ký tự (min hợp lệ) | Giả lập builtins.input trả về ["a"] | prompt_nonempty("P: ") | Trả về "a", gọi input 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-06` | Cận biên | Số lần lặp while = 1 (lần đầu rỗng 0 ký tự; lần 2 dài 1 ký tự) | Giả lập builtins.input trả về ["", "a"] | prompt_nonempty("P: ") | Trả về "a", gọi input 2 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-248-BB-07` | Cận biên | Số lần lặp while = 2 (rỗng 2 lần liên tiếp rồi hợp lệ) | Giả lập builtins.input trả về ["", "", "a"] | prompt_nonempty("P: ") | Trả về "a", gọi input 3 lần | Đúng như kết quả mong đợi | **Pass** |
