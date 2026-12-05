# Kiểm thử Hộp đen hợp nhất — V2-122 (`adopt_profile_picture`)

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_122_adopt_profile_picture.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Profile.profile_picture | P1: None (falsy) → thoát sớm; P2: ảnh có user_id is None → gán picture.user = user và lưu; P3: ảnh có user_id khác None → giữ nguyên chủ ảnh | — |
| User.profile_picture_id | P1: None / falsy → gán user.profile_picture = picture và lưu; P2: khác None / truthy → không ghi đè ảnh đại diện của user | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-122-BB-01` | Phân hoạch | profile.profile_picture: P1; user.profile_picture_id: P1 | profile.profile_picture = None | adopt_profile_picture(profile, user) | Trả về None, không gọi user.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-02` | Phân hoạch | profile.profile_picture: P2; user.profile_picture_id: P1 | picture.user_id = None, user.profile_picture_id = None | adopt_profile_picture(profile, user) | Gán picture.user = user, gọi picture.save(update_fields=['user']); gán user.profile_picture = picture, gọi user.save(update_fields=['profile_picture']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-03` | Phân hoạch | profile.profile_picture: P2; user.profile_picture_id: P2 | picture.user_id = None, user.profile_picture_id = 99 | adopt_profile_picture(profile, user) | Gán picture.user = user, gọi picture.save(update_fields=['user']); không gọi user.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-04` | Phân hoạch | profile.profile_picture: P3; user.profile_picture_id: P1 | picture.user_id = 7, user.profile_picture_id = None | adopt_profile_picture(profile, user) | Không gọi picture.save(); gán user.profile_picture = picture, gọi user.save(update_fields=['profile_picture']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-05` | Phân hoạch | profile.profile_picture: P3; user.profile_picture_id: P2 | picture.user_id = 7, user.profile_picture_id = 99 | adopt_profile_picture(profile, user) | Không gọi picture.save() và không gọi user.save() | Đúng như kết quả mong đợi | **Pass** |
