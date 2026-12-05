# Kiểm thử Hộp đen hợp nhất — V2-288 (`speaker_access_events_for_user`)

- **File nguồn:** `src/pretalx/event/domain/queries/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_288_speaker_access_events_for_user.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.is_administrator | P1: True (quản trị hệ thống) → trả về Event.objects.all(), không truy vấn user.teams; P2: False (người dùng thường) → lọc Event theo quyền submission và reviewer của user.teams.all() và gọi .distinct() | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-288-BB-01` | Phân hoạch | user.is_administrator: P1 (True) | Stub Event.objects.all() trả về all_events_qs, user.teams.all là mock | speaker_access_events_for_user(user=admin_user) | Trả về all_events_qs; không gọi user.teams.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-288-BB-02` | Phân hoạch | user.is_administrator: P2 (False) | Stub Event.objects.filter và user.teams.all() | speaker_access_events_for_user(user=normal_user) | Gọi user.teams.all(), lọc nhóm submission & reviewer, gọi Event.objects.filter(...).values('pk') và Event.objects.filter(...).distinct(), trả về QuerySet kết quả | Đúng như kết quả mong đợi | **Pass** |
