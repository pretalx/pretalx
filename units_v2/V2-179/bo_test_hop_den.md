# Bộ kiểm thử Hộp đen hợp nhất — V2-179 (`MailDelete.post`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_179_MailDelete_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - ``self.queryset` (số lượng mail `mail_count`)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `mail_count`: 0 (biên rỗng), 1 (cận biên số ít), 2 (cận biên số nhiều).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.action_back_url`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| ``self.queryset` (số lượng mail `mail_count`)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `mail_count`: 0 (biên rỗng), 1 (cận biên số ít), 2 (cận biên số nhiều) |
| `self.action_back_url` | str / độ dài (int) | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-179-BB-01` | Phân hoạch yếu | self.queryset: P1 (rỗng) | self.action_back_url="/orga/mails/" | self.queryset=[] | Gọi messages.error đúng thông điệp; không gọi messages.success; trả về redirect 302 đến "/orga/mails/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-02` | Phân hoạch yếu | self.queryset: P2 (1 mail) | self.action_back_url="/orga/mails/", user=u1 | self.queryset=[m1] | m1.log_action("pretalx.mail.delete", person=u1, orga=True), m1.delete(), messages.success với "The email has been discarded.", redirect "/orga/mails/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-03` | Phân hoạch yếu | self.queryset: P3 (nhiều mail) | self.action_back_url="/orga/mails/", user=u1 | self.queryset=[m1, m2, m3] | Cả 3 mail gọi log_action và delete(); messages.success với "3 emails have been discarded."; redirect "/orga/mails/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-04` | Biên | mail_count == 0 (min=0, rỗng) | self.action_back_url="/back/" | self.queryset=[] | messages.error, không gọi messages.success, redirect "/back/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-05` | Cận biên | mail_count == 1 (min+1, biên số ít) | self.action_back_url="/back/" | self.queryset=[m1] | Xóa 1 mail, messages.success(..., "The email has been discarded."), redirect "/back/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-06` | Cận biên | mail_count == 2 (min+2, biên số nhiều) | self.action_back_url="/back/" | self.queryset=[m1, m2] | Xóa 2 mail, messages.success(..., "2 emails have been discarded."), redirect "/back/" | Đúng như kết quả mong đợi | **Pass** |
