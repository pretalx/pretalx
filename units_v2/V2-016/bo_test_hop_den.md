# Bộ kiểm thử Hộp đen hợp nhất — V2-016 (`ProfileView.post`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_016_ProfileView_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `POST form`, `login_form.email_change_requested`, `'contact_email' in changed_data`, `profile/questions has_changed`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `POST form` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: 'cancel_email_change'; P2: login form; P3: profile form; P4: questions form | P5: không form nào bound/hợp lệ | không có biên số – chỉ phân hoạch |
| `login_form.email_change_requested` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| `'contact_email' in changed_data` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| `profile/questions has_changed` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U069-BB-01` | Phân hoạch | POST form: P1 | user có email change đang chờ | POST form=cancel_email_change | cancel_email_change(user) được gọi; message success email_change_cancelled; redirect tới cfp:event.user.view | Đúng như kết quả mong đợi | **Pass** |
| `U069-BB-02` | Phân hoạch | POST form: P2; login_form.email_change_requested: P1; 'contact_email' in changed_data: P2 | user đăng nhập | POST login form: email mới + old_password đúng, contact_email không đổi | Lưu login form; messages.info email_confirmation_sent chứa email mới; không log_action; message saved; redirect cfp:event.user.view | Đúng như kết quả mong đợi | **Pass** |
| `U069-BB-03` | Phân hoạch | POST form: P2; login_form.email_change_requested: P2; 'contact_email' in changed_data: P1 | user đăng nhập | POST login form chỉ đổi contact_email (email không đổi) | Không có messages.info; speaker.log_action('pretalx.user.profile.update', old_data, new_data); message saved; redirect | Đúng như kết quả mong đợi | **Pass** |
| `U069-BB-04` | Phân hoạch | POST form: P3; profile/questions has_changed: P1 | user đăng nhập có profile | POST form=profile name='New' | profile lưu name='New'; log_action 'pretalx.user.profile.update'; message saved; redirect | Đúng như kết quả mong đợi | **Pass** |
| `U069-BB-05` | Phân hoạch | POST form: P4; profile/questions has_changed: P2 | event có câu hỏi speaker, user đã trả lời | POST form=questions với answer giống cũ | Lưu questions form; không tạo log; message saved; redirect | Đúng như kết quả mong đợi | **Pass** |
| `U069-BB-06` | Phân hoạch | POST form: P5 | - | POST form=profile dữ liệu không hợp lệ (name rỗng bắt buộc) | Trả về super().get(): render lại trang 200 có lỗi form, không lưu | Đúng như kết quả mong đợi | **Pass** |
