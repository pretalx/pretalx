# U069 · `ProfileView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 141–199)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U069_ProfileView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `POST form`, `login_form.email_change_requested`, `'contact_email' in changed_data`, `profile/questions has_changed`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| POST form | P1: 'cancel_email_change'; P2: login form; P3: profile form; P4: questions form | P5: không form nào bound/hợp lệ | không có biên số – chỉ phân hoạch |
| login_form.email_change_requested | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| 'contact_email' in changed_data | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| profile/questions has_changed | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U069-BB-01 | POST form: P1 | user có email change đang chờ | POST form=cancel_email_change | cancel_email_change(user) được gọi; message success email_change_cancelled; redirect tới cfp:event.user.view | Đúng như kết quả mong đợi | Pass |
| U069-BB-02 | POST form: P2; login_form.email_change_requested: P1; 'contact_email' in changed_data: P2 | user đăng nhập | POST login form: email mới + old_password đúng, contact_email không đổi | Lưu login form; messages.info email_confirmation_sent chứa email mới; không log_action; message saved; redirect cfp:event.user.view | Đúng như kết quả mong đợi | Pass |
| U069-BB-03 | POST form: P2; login_form.email_change_requested: P2; 'contact_email' in changed_data: P1 | user đăng nhập | POST login form chỉ đổi contact_email (email không đổi) | Không có messages.info; speaker.log_action('pretalx.user.profile.update', old_data, new_data); message saved; redirect | Đúng như kết quả mong đợi | Pass |
| U069-BB-04 | POST form: P3; profile/questions has_changed: P1 | user đăng nhập có profile | POST form=profile name='New' | profile lưu name='New'; log_action 'pretalx.user.profile.update'; message saved; redirect | Đúng như kết quả mong đợi | Pass |
| U069-BB-05 | POST form: P4; profile/questions has_changed: P2 | event có câu hỏi speaker, user đã trả lời | POST form=questions với answer giống cũ | Lưu questions form; không tạo log; message saved; redirect | Đúng như kết quả mong đợi | Pass |
| U069-BB-06 | POST form: P5 | - | POST form=profile dữ liệu không hợp lệ (name rỗng bắt buộc) | Trả về super().get(): render lại trang 200 có lỗi form, không lưu | Đúng như kết quả mong đợi | Pass |
