# Kiểm thử Hộp đen hợp nhất — V2-016 (`ProfileView.post`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_016_ProfileView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| POST form | P1: 'cancel_email_change'; P2: login form; P3: profile form; P4: questions form | P5: không form nào bound/hợp lệ |
| Login_form.email_change_requested | P1: True; P2: False | — |
| 'contact_email' in changed_data | P1: có; P2: không | — |
| Profile/questions has_changed | P1: True; P2: False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-016-BB-01` | Phân hoạch | POST form: P1 | user có email change đang chờ | POST form=cancel_email_change | cancel_email_change(user) được gọi; message success email_change_cancelled; redirect tới cfp:event.user.view | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-02` | Phân hoạch | POST form: P2; login_form.email_change_requested: P1; 'contact_email' in changed_data: P2 | user đăng nhập | POST login form: email mới + old_password đúng, contact_email không đổi | Lưu login form; messages.info email_confirmation_sent chứa email mới; không log_action; message saved; redirect cfp:event.user.view | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-03` | Phân hoạch | POST form: P2; login_form.email_change_requested: P2; 'contact_email' in changed_data: P1 | user đăng nhập | POST login form chỉ đổi contact_email (email không đổi) | Không có messages.info; speaker.log_action('pretalx.user.profile.update', old_data, new_data); message saved; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-04` | Phân hoạch | POST form: P3; profile/questions has_changed: P1 | user đăng nhập có profile | POST form=profile name='New' | profile lưu name='New'; log_action 'pretalx.user.profile.update'; message saved; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-05` | Phân hoạch | POST form: P4; profile/questions has_changed: P2 | event có câu hỏi speaker, user đã trả lời | POST form=questions với answer giống cũ | Lưu questions form; không tạo log; message saved; redirect | Đúng như kết quả mong đợi | **Pass** |
| `V2-016-BB-06` | Phân hoạch | POST form: P5 | - | POST form=profile dữ liệu không hợp lệ (name rỗng bắt buộc) | Trả về super().get(): render lại trang 200 có lỗi form, không lưu | Đúng như kết quả mong đợi | **Pass** |
