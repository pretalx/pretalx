# Bộ kiểm thử Hộp đen hợp nhất — V2-369 (`SpeakerProfile.get_instance_data`)

- **File nguồn:** `src/pretalx/person/models/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_369_SpeakerProfile_get_instance_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._state.adding`, `self.name & self.user (khi adding=False)`, `self.profile_picture_id & self.profile_picture.avatar (khi adding=False)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._state.adding` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: True (chưa lưu DB) → không bổ sung data; P2: False (đã lưu DB) → bổ sung name, email, user_email, profile_picture | — (kiểu bool) | bool không có biên |
| `self.name & self.user (khi adding=False)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: self.name có giá trị & self.user có giá trị; P2: self.name rỗng & self.user có giá trị (dùng user.name); P3: self.name rỗng & self.user=None | — | không có biên số – chỉ phân hoạch |
| `self.profile_picture_id & self.profile_picture.avatar (khi adding=False)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: profile_picture_id truthy và avatar truthy → avatar.name; P2: profile_picture_id=None hoặc avatar falsy → None | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-369-BB-01` | Phân hoạch | _state.adding: P1 | super().get_instance_data() trả về {"code": "ABC", "invitation_token": "tok"} | adding=True | {"code": "ABC"} (đã xóa "invitation_token", không thêm name/user_email/profile_picture) | Đúng như kết quả mong đợi | **Pass** |
| `V2-369-BB-02` | Phân hoạch | _state.adding: P2; name/user: P1; picture: P1 | super().get_instance_data() trả về {"code": "ABC", "invitation_token": "tok"} | adding=False, name="Alice", email="a@p.org", user=(name="U", email="u@p.org"), profile_picture_id=5, avatar.name="av.png" | {"code": "ABC", "name": "Alice", "email": "a@p.org", "user_email": "u@p.org", "profile_picture": "av.png"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-369-BB-03` | Phân hoạch | _state.adding: P2; name/user: P2; picture: P2 (profile_picture_id=None) | super().get_instance_data() trả về {"code": "XYZ"} | adding=False, name="", email="e@p.org", user=(name="Bob", email="b@p.org"), profile_picture_id=None | {"code": "XYZ", "name": "Bob", "email": "e@p.org", "user_email": "b@p.org", "profile_picture": None} | Đúng như kết quả mong đợi | **Pass** |
| `V2-369-BB-04` | Phân hoạch | _state.adding: P2; name/user: P3 (user=None); picture: P2 (avatar=None) | super().get_instance_data() trả về {"code": "QWE"} | adding=False, name=None, email=None, user=None, profile_picture_id=3, avatar=None | {"code": "QWE", "name": None, "email": None, "user_email": None, "profile_picture": None} | Đúng như kết quả mong đợi | **Pass** |
