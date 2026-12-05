# Bộ kiểm thử Hộp đen hợp nhất — V2-122 (`adopt_profile_picture`)

- **File nguồn:** `src/pretalx/person/domain/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_122_adopt_profile_picture.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `profile.profile_picture`, `user.profile_picture_id`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `profile.profile_picture` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (falsy) → thoát sớm; P2: ảnh có user_id is None → gán picture.user = user và lưu; P3: ảnh có user_id khác None → giữ nguyên chủ ảnh | — | không có biên số – chỉ phân hoạch |
| `user.profile_picture_id` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None / falsy → gán user.profile_picture = picture và lưu; P2: khác None / truthy → không ghi đè ảnh đại diện của user | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-122-BB-01` | Phân hoạch | profile.profile_picture: P1; user.profile_picture_id: P1 | profile.profile_picture = None | adopt_profile_picture(profile, user) | Trả về None, không gọi user.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-02` | Phân hoạch | profile.profile_picture: P2; user.profile_picture_id: P1 | picture.user_id = None, user.profile_picture_id = None | adopt_profile_picture(profile, user) | Gán picture.user = user, gọi picture.save(update_fields=['user']); gán user.profile_picture = picture, gọi user.save(update_fields=['profile_picture']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-03` | Phân hoạch | profile.profile_picture: P2; user.profile_picture_id: P2 | picture.user_id = None, user.profile_picture_id = 99 | adopt_profile_picture(profile, user) | Gán picture.user = user, gọi picture.save(update_fields=['user']); không gọi user.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-04` | Phân hoạch | profile.profile_picture: P3; user.profile_picture_id: P1 | picture.user_id = 7, user.profile_picture_id = None | adopt_profile_picture(profile, user) | Không gọi picture.save(); gán user.profile_picture = picture, gọi user.save(update_fields=['profile_picture']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-122-BB-05` | Phân hoạch | profile.profile_picture: P3; user.profile_picture_id: P2 | picture.user_id = 7, user.profile_picture_id = 99 | adopt_profile_picture(profile, user) | Không gọi picture.save() và không gọi user.save() | Đúng như kết quả mong đợi | **Pass** |
