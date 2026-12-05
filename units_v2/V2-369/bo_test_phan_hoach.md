# V2-369 · `SpeakerProfile.get_instance_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/profile.py` (dòng 242–257)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_369_SpeakerProfile_get_instance_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self._state.adding``, ``self.name` & `self.user` (khi `adding=False`)`, ``self.profile_picture_id` & `self.profile_picture.avatar` (khi `adding=False`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self._state.adding` | P1: `True` (chưa lưu DB) → không bổ sung `data`; P2: `False` (đã lưu DB) → bổ sung `name`, `email`, `user_email`, `profile_picture` | — (kiểu bool) | `bool` không có biên |
| `self.name` & `self.user` (khi `adding=False`) | P1: `self.name` có giá trị & `self.user` có giá trị; P2: `self.name` rỗng & `self.user` có giá trị (dùng `user.name`); P3: `self.name` rỗng & `self.user=None` | — | không có biên số – chỉ phân hoạch |
| `self.profile_picture_id` & `self.profile_picture.avatar` (khi `adding=False`) | P1: `profile_picture_id` truthy và `avatar` truthy → `avatar.name`; P2: `profile_picture_id=None` hoặc `avatar` falsy → `None` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-369-BB-01 | _state.adding: P1 | `super().get_instance_data()` trả về `{"code": "ABC", "invitation_token": "tok"}` | `adding=True` | `{"code": "ABC"}` (đã xóa `"invitation_token"`, không thêm `name`/`user_email`/`profile_picture`) | Đúng như kết quả mong đợi | Pass |
| V2-369-BB-02 | _state.adding: P2; name/user: P1; picture: P1 | `super().get_instance_data()` trả về `{"code": "ABC", "invitation_token": "tok"}` | `adding=False`, `name="Alice"`, `email="a@p.org"`, `user=(name="U", email="u@p.org")`, `profile_picture_id=5`, `avatar.name="av.png"` | `{"code": "ABC", "name": "Alice", "email": "a@p.org", "user_email": "u@p.org", "profile_picture": "av.png"}` | Đúng như kết quả mong đợi | Pass |
| V2-369-BB-03 | _state.adding: P2; name/user: P2; picture: P2 (`profile_picture_id=None`) | `super().get_instance_data()` trả về `{"code": "XYZ"}` | `adding=False`, `name=""`, `email="e@p.org"`, `user=(name="Bob", email="b@p.org")`, `profile_picture_id=None` | `{"code": "XYZ", "name": "Bob", "email": "e@p.org", "user_email": "b@p.org", "profile_picture": None}` | Đúng như kết quả mong đợi | Pass |
| V2-369-BB-04 | _state.adding: P2; name/user: P3 (`user=None`); picture: P2 (`avatar=None`) | `super().get_instance_data()` trả về `{"code": "QWE"}` | `adding=False`, `name=None`, `email=None`, `user=None`, `profile_picture_id=3`, `avatar=None` | `{"code": "QWE", "name": None, "email": None, "user_email": None, "profile_picture": None}` | Đúng như kết quả mong đợi | Pass |
