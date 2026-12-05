# V2-179 · `MailDelete.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 250–276)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_179_MailDelete_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.queryset` (số lượng mail `mail_count`)`, ``self.action_back_url``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.queryset` (số lượng mail `mail_count`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.queryset` (số lượng mail `mail_count`) | P1: rỗng (`mail_count == 0`) → `messages.error` + redirect; P2: 1 mail (`mail_count == 1`) → xóa + `messages.success` số ít + redirect; P3: nhiều mail (`mail_count >= 2`) → xóa tất cả + `messages.success` số nhiều + redirect | không có | `mail_count`: 0 (biên rỗng), 1 (cận biên số ít), 2 (cận biên số nhiều) |
| `self.action_back_url` | P1: chuỗi URL hợp lệ (vd `"/orga/mails/"`) | không có | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-179-BB-01 | `self.queryset`: P1 (rỗng) | `self.action_back_url="/orga/mails/"` | `self.queryset=[]` | Gọi `messages.error` đúng thông điệp; không gọi `messages.success`; trả về redirect 302 đến `"/orga/mails/"` | Đúng như kết quả mong đợi | Pass |
| V2-179-BB-02 | `self.queryset`: P2 (1 mail) | `self.action_back_url="/orga/mails/"`, `user=u1` | `self.queryset=[m1]` | `m1.log_action("pretalx.mail.delete", person=u1, orga=True)`, `m1.delete()`, `messages.success` với `"The email has been discarded."`, redirect `"/orga/mails/"` | Đúng như kết quả mong đợi | Pass |
| V2-179-BB-03 | `self.queryset`: P3 (nhiều mail) | `self.action_back_url="/orga/mails/"`, `user=u1` | `self.queryset=[m1, m2, m3]` | Cả 3 mail gọi `log_action` và `delete()`; `messages.success` với `"3 emails have been discarded."`; redirect `"/orga/mails/"` | Đúng như kết quả mong đợi | Pass |
