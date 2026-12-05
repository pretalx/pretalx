# Kiểm thử Hộp đen hợp nhất — V2-374 (`apply_signup_capacity_defaults`)

- **File nguồn:** `src/pretalx/schedule/domain/release.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_374_apply_signup_capacity_defaults.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Schedule | P1: đối tượng schedule hợp lệ có event.get_feature_flag("attendee_signup") == True; P2: đối tượng schedule hợp lệ có event.get_feature_flag("attendee_signup") == False | P3: schedule=None → AttributeError |
| User | P1: None (mặc định); P2: đối tượng user hợp lệ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-374-BB-01` | Phân hoạch | schedule: P2 (attendee_signup=False); user: P1 | Stub Submission.objects.filter, annotate_requires_signup, apply_signup_capacity_changes | apply_signup_capacity_defaults(schedule_flag_off, user=None) | Trả về None, không truy vấn Submission và không gọi apply_signup_capacity_changes | Đúng như kết quả mong đợi | **Pass** |
| `V2-374-BB-02` | Phân hoạch | schedule: P1 (attendee_signup=True); user: P1 (None) | Stub queryset trả về [sub1(room_capacity=50)], stub apply_signup_capacity_changes | apply_signup_capacity_defaults(schedule_flag_on, user=None) | Gọi apply_signup_capacity_changes(schedule.event, [(sub1, 50)], user=None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-374-BB-03` | Phân hoạch | schedule: P1 (attendee_signup=True); user: P2 (user) | Stub queryset trả về [sub1(room_capacity=30), sub2(room_capacity=80)] | apply_signup_capacity_defaults(schedule_flag_on, user=user) | Gọi apply_signup_capacity_changes(schedule.event, [(sub1, 30), (sub2, 80)], user=user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-374-BB-04` | Phân hoạch | schedule: P3 (None); user: P1 | — | apply_signup_capacity_defaults(None) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
