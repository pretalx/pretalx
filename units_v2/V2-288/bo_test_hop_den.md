# Bộ kiểm thử Hộp đen hợp nhất — V2-288 (`speaker_access_events_for_user`)

- **File nguồn:** `src/pretalx/event/domain/queries/team.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_288_speaker_access_events_for_user.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user.is_administrator`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user.is_administrator` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: True (quản trị hệ thống) → trả về Event.objects.all(), không truy vấn user.teams; P2: False (người dùng thường) → lọc Event theo quyền submission và reviewer của user.teams.all() và gọi .distinct() | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-288-BB-01` | Phân hoạch | user.is_administrator: P1 (True) | Stub Event.objects.all() trả về all_events_qs, user.teams.all là mock | speaker_access_events_for_user(user=admin_user) | Trả về all_events_qs; không gọi user.teams.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-288-BB-02` | Phân hoạch | user.is_administrator: P2 (False) | Stub Event.objects.filter và user.teams.all() | speaker_access_events_for_user(user=normal_user) | Gọi user.teams.all(), lọc nhóm submission & reviewer, gọi Event.objects.filter(...).values('pk') và Event.objects.filter(...).distinct(), trả về QuerySet kết quả | Đúng như kết quả mong đợi | **Pass** |
