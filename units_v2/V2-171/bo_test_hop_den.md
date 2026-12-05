# Bộ kiểm thử Hộp đen hợp nhất — V2-171 (`delivery_text`)

- **File nguồn:** `src/pretalx/mail/domain/render.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_171_delivery_text.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `mail.event.mail_settings["signature"]` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài chuỗi `signature`: 0 ký tự (`""`, Biên) vs 1 ký tự (`"a"`, Cận biên); tiền tố: `"-- "` (3 ký tự, Biên) vs `"--"` (2 ký tự, Cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `mail.event`, `mail.event.mail_settings['signature']`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `mail.event` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None → trả về nguyên mail.text; P2: có đối tượng event → kiểm tra mail_settings['signature'] | không có | Không có biên số – chỉ phân hoạch |
| `mail.event.mail_settings['signature']` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: rỗng ('' / None) → trả về nguyên mail.text; P2: không rỗng và sig.strip().startswith('-- ') là True → nối trực tiếp \n{sig}; P3: không rỗng và sig.strip().startswith('-- ') là False → nối \n-- \n{sig} | không có | Không có biên số – chỉ phân hoạch |
| `mail.event.mail_settings["signature"]` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | độ dài chuỗi `signature`: 0 ký tự (`""`, Biên) vs 1 ký tự (`"a"`, Cận biên); tiền tố: `"-- "` (3 ký tự, Biên) vs `"--"` (2 ký tự, Cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-171-BB-01` | Phân hoạch | mail.event: P1 | Không có | mail(text='Hello', event=None) | 'Hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-02` | Phân hoạch | mail.event: P2; signature: P1 | Không có | mail(text='Hello', event=Event(signature='')) | 'Hello' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-03` | Phân hoạch | mail.event: P2; signature: P2 | Không có | mail(text='Hello', event=Event(signature='-- \nTeam')) | 'Hello\n-- \nTeam' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-04` | Phân hoạch | mail.event: P2; signature: P2 (có khoảng trắng đầu) | Không có | mail(text='Hello', event=Event(signature='  -- \nTeam')) | 'Hello\n  -- \nTeam' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-05` | Phân hoạch | mail.event: P2; signature: P3 | Không có | mail(text='Hello', event=Event(signature='Best regards')) | 'Hello\n-- \nBest regards' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-06` | Biên | signature: độ dài 0 ('') | Không có | mail(text='Hi', event=Event(signature='')) | 'Hi' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-07` | Cận biên | signature: độ dài 1 ('a') | Không có | mail(text='Hi', event=Event(signature='a')) | 'Hi\n-- \na' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-08` | Cận biên | signature: tiền tố '--' (2 ký tự, thiếu dấu cách cuối) | Không có | mail(text='Hi', event=Event(signature='--')) | 'Hi\n-- \n--' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-09` | Biên | signature: tiền tố '-- ' (3 ký tự, .strip() xóa dấu cách cuối) | Không có | mail(text='Hi', event=Event(signature='-- ')) | 'Hi\n-- \n-- ' | Đúng như kết quả mong đợi | **Pass** |
| `V2-171-BB-10` | Cận biên | signature: '-- x' (4 ký tự, sau .strip() bắt đầu bằng '-- ') | Không có | mail(text='Hi', event=Event(signature='-- x')) | 'Hi\n-- x' | Đúng như kết quả mong đợi | **Pass** |
