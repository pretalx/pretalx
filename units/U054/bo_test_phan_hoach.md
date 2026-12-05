# U054 · `UserSettings.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/person.py` (dòng 81–128)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U054_UserSettings_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.POST['form'] | P1: 'cancel_email_change'; P2: 'login'; P3: 'profile'; P4: 'token' | P5: thiếu/giá trị khác (vd 'xyz') | không có biên số – chỉ phân hoạch |
| tính hợp lệ của form được bind (login/profile/token) | V1: form hợp lệ (is_valid()=True) | V2: form không hợp lệ | không có biên số – chỉ phân hoạch |
| login_form.email_change_requested | E1: True (email mới khác email cũ); E2: False | - | không có biên số – chỉ phân hoạch |
| is_any_organiser(request.user, None) | O1: True (user thuộc ít nhất 1 team); O2: False | - | không có biên số – chỉ phân hoạch |
| request.POST['tokenupgrade'] | U1: pk token thuộc user | U2: pk không tồn tại / thuộc user khác; U3: không phải số ('abc'); U4: thiếu/rỗng | không có biên số – chỉ phân hoạch |
| request.POST['revoke'] | R1: pk token thuộc user | R2: pk không tồn tại / thuộc user khác; R3: thiếu/rỗng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U054-BB-01 | POST['form']: P1 | user đăng nhập có pending email change | POST form='cancel_email_change' | cancel_email_change(user) được gọi (pending email bị huỷ); message success phrases.base.email_change_cancelled; 302 redirect tới reverse('orga:user.view') | Đúng như kết quả mong đợi | Pass |
| U054-BB-02 | POST['form']: P2; is_valid: V1; email_change_requested: E2 | user có mật khẩu 'oldpw' | POST form='login', old_password đúng, password/password_repeat mới hợp lệ, email giữ nguyên | Mật khẩu được đổi; message success phrases.base.saved; KHÔNG có message info email_confirmation_sent; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-03 | POST['form']: P2; is_valid: V1; email_change_requested: E1 | user email a@x.com | POST form='login', old_password đúng, email='b@x.com' | message success saved + message info phrases.base.email_confirmation_sent chứa 'b@x.com'; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-04 | POST['form']: P3; is_valid: V1 | user đăng nhập | POST form='profile', name='New Name' hợp lệ | user.name='New Name' lưu DB; message success saved; ActivityLog 'pretalx.user.profile.update' được tạo; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-05 | POST['form']: P4; is_valid: V1; is_any_organiser: O1 | user là thành viên team của organiser | POST form='token', name='ci', endpoints/permissions hợp lệ | Tạo 1 UserApiToken mới; message info chứa 'This is your new API token...' + token.token; log 'pretalx.user.token.create'; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-06 | POST['form']: P4; is_valid: V1; is_any_organiser: O2 | user không thuộc team nào | POST form='token' dữ liệu hợp lệ | Nhánh token bị bỏ qua (không phải organiser); không có tokenupgrade/revoke → rơi vào else: không tạo token (số token không đổi); message error error_saving_changes; 200 render orga/user.html | Đúng như kết quả mong đợi | Pass |
| U054-BB-07 | POST['tokenupgrade']: U1 | user có token T1 (version cũ); không gửi khoá form/revoke | POST tokenupgrade=T1.pk | upgrade_token(T1) được gọi (token lên phiên bản hiện tại); message success 'The API token has been upgraded.'; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-08 | POST['revoke']: R1 | user có token T1 còn hiệu lực; không gửi khoá form/tokenupgrade | POST revoke=T1.pk | revoke_token(T1) được gọi (T1 hết hiệu lực); message success 'The API token was revoked.'; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-09 | POST['form']: P5; POST['tokenupgrade']: U1 | user có token T1 (version cũ); không có pending email change | POST form='xyz', tokenupgrade=T1.pk | form='xyz' không khớp nhánh nào (login/profile/token form không bound) → rơi xuống nhánh tokenupgrade: upgrade_token(T1) được gọi; message success 'The API token has been upgraded.'; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-10 | POST['form']: P2; is_valid: V2 | user đăng nhập | POST form='login', old_password sai | Không đổi gì; message error phrases.base.error_saving_changes; trả về 200 render orga/user.html (login_form có lỗi) | Đúng như kết quả mong đợi | Pass |
| U054-BB-11 | POST['tokenupgrade']: U2 | token T9 thuộc user khác; không gửi khoá form/revoke | POST tokenupgrade=T9.pk | T9 không đổi; không có message; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-12 | POST['tokenupgrade']: U3 | user đăng nhập; không gửi khoá form/revoke | POST tokenupgrade='abc' | Mong đợi xử lý như không tìm thấy: 302 tới orga:user.view, không đổi gì. Thực tế filter(pk='abc') ném ValueError → 500 [NGHI LỖI: pk không phải số không được kiểm tra trước khi lọc] | XFAIL (NGHI LỖI: pk không phải số không được kiểm tra trước khi lọc (ValueError)) | XFAIL |
| U054-BB-13 | POST['tokenupgrade']: U4; POST['revoke']: R1 | user có token T1 còn hiệu lực; không gửi khoá form | POST tokenupgrade='', revoke=T1.pk | tokenupgrade rỗng bị bỏ qua (falsy) → nhánh revoke chạy: revoke_token(T1) được gọi; message success 'The API token was revoked.'; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-14 | POST['revoke']: R2 | user đăng nhập; không có token pk=99999; không gửi khoá form/tokenupgrade | POST revoke=99999 | Không thay đổi DB; không có message; 302 tới orga:user.view | Đúng như kết quả mong đợi | Pass |
| U054-BB-15 | POST['revoke']: R3 | user đăng nhập; không gửi khoá form/tokenupgrade (nhánh revoke chỉ tới được khi các nhánh trước không chạy) | POST revoke='' | revoke rỗng → rơi vào else: message error phrases.base.error_saving_changes; 200 render orga/user.html (self.get); không token nào bị thu hồi | Đúng như kết quả mong đợi | Pass |
