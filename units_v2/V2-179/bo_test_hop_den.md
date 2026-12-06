# Kiểm thử Hộp đen hợp nhất — V2-179 (`MailDelete.post`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_179_MailDelete_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng thư cần xóa (self.queryset) | Số lượng phần tử (bước nhảy 1) | 3 thư | 0 (không thể < 0, báo lỗi), 1 (số ít), 2 (số nhiều) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đường dẫn quay lại (self.action_back_url), Người thực hiện (self.request.user), Yêu cầu HTTP (request).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số lượng thư cần xóa (self.queryset) | P1: Rỗng (0 thư → báo lỗi, không xóa); P2: Đúng 1 thư (thông báo số ít); P3: Từ 2 thư trở lên (thông báo số nhiều) | — |
| Đường dẫn quay lại (self.action_back_url) | P1: Chuỗi URL chuyển hướng hợp lệ sau khi xử lý | — |
| Người thực hiện (self.request.user) | P1: Tài khoản người dùng hợp lệ để ghi nhật ký xóa | — |
| Yêu cầu HTTP (request) | P1: Đối tượng yêu cầu HTTP hợp lệ để gắn thông báo | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-179-BB-01` | Phân hoạch yếu | self.queryset: P1 (rỗng) | self.action_back_url="/orga/mails/" | self.queryset=[] | Gọi messages.error đúng thông điệp; không gọi messages.success; trả về redirect 302 đến "/orga/mails/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-02` | Phân hoạch yếu | self.queryset: P2 (1 mail) | self.action_back_url="/orga/mails/", user=u1 | self.queryset=[m1] | m1.log_action("pretalx.mail.delete", person=u1, orga=True), m1.delete(), messages.success với "The email has been discarded.", redirect "/orga/mails/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-03` | Phân hoạch yếu | self.queryset: P3 (nhiều mail) | self.action_back_url="/orga/mails/", user=u1 | self.queryset=[m1, m2, m3] | Cả 3 mail gọi log_action và delete(); messages.success với "3 emails have been discarded."; redirect "/orga/mails/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-04` | Biên | mail_count == 0 (min=0, rỗng) | self.action_back_url="/back/" | self.queryset=[] | messages.error, không gọi messages.success, redirect "/back/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-05` | Cận biên | mail_count == 1 (min+1, biên số ít) | self.action_back_url="/back/" | self.queryset=[m1] | Xóa 1 mail, messages.success(..., "The email has been discarded."), redirect "/back/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-179-BB-06` | Cận biên | mail_count == 2 (min+2, biên số nhiều) | self.action_back_url="/back/" | self.queryset=[m1, m2] | Xóa 2 mail, messages.success(..., "2 emails have been discarded."), redirect "/back/" | Đúng như kết quả mong đợi | **Pass** |
