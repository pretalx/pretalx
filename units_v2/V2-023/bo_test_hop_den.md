# Kiểm thử Hộp đen hợp nhất — V2-023 (`AddSpeakerForm.clean`)

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_023_AddSpeakerForm_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Diễn giả (data['speaker']) | P1: hồ sơ diễn giả do hệ thống quản lý có email; P2: hồ sơ diễn giả không do hệ thống quản lý; P3: chuỗi email; P4: rỗng hoặc None | P5: hồ sơ diễn giả do hệ thống quản lý nhưng không có email (khi gửi lời mời) → lỗi send_invite |
| Email (data['email']) | P1: có email (hoặc chép từ speaker); P2: rỗng | — |
| Gửi lời mời (data['send_invite']) | P1: Bật (True); P2: Tắt (False) | — |
| Tên diễn giả (data['name']) | P1: có tên; P2: rỗng hoặc None | — |
| Xác nhận không cần email (data['confirm_email_less']) | P1: Bật (True); P2: Tắt (False) khi đã có email hoặc không có tên | P3: Tắt (False) khi có tên nhưng không có email → lỗi confirm_email_less |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-023-BB-01` | Phân hoạch | speaker: P5; send_invite: P1 | SpeakerProfile(is_managed=True, effective_email='') | {'speaker': spk, 'send_invite': True} | Thêm lỗi ở 'send_invite', không gọi _validate_invite_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-02` | Phân hoạch | speaker: P1; send_invite: P1 | SpeakerProfile(is_managed=True, effective_email='a@b.com') | {'speaker': spk, 'send_invite': True} | Không lỗi, gọi _validate_invite_text(data), trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-03` | Phân hoạch | speaker: P2; send_invite: P2 | SpeakerProfile(is_managed=False, effective_email='') | {'speaker': spk, 'send_invite': False} | Không lỗi, không gọi _validate_invite_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-04` | Phân hoạch | speaker: P3; send_invite: P1 | — | {'speaker': 'new@b.com', 'send_invite': True} | data['email'] == 'new@b.com', gọi _validate_invite_text(data), không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-05` | Phân hoạch | speaker: P4; email: P1; send_invite: P2; name: P2 | — | {'speaker': None, 'email': 'e@b.com', 'send_invite': False} | Không lỗi, không gọi _validate_invite_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-06` | Phân hoạch | speaker: P4; email: P2; name: P1; confirm_email_less: P3 | — | {'speaker': None, 'email': '', 'name': 'Alice', 'confirm_email_less': False} | Thêm lỗi ở 'confirm_email_less', trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-07` | Phân hoạch | speaker: P4; email: P2; name: P1; confirm_email_less: P1 | — | {'speaker': None, 'email': '', 'name': 'Alice', 'confirm_email_less': True} | Không lỗi, trả về data | Đúng như kết quả mong đợi | **Pass** |
