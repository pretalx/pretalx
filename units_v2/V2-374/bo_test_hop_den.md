# Bộ kiểm thử Hộp đen hợp nhất — V2-374 (`apply_signup_capacity_defaults`)

- **File nguồn:** `src/pretalx/schedule/domain/release.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_374_apply_signup_capacity_defaults.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `schedule`, `user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `schedule` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: đối tượng schedule hợp lệ có event.get_feature_flag("attendee_signup") == True; P2: đối tượng schedule hợp lệ có event.get_feature_flag("attendee_signup") == False | P3: schedule=None → AttributeError | không có biên số – chỉ phân hoạch |
| `user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (mặc định); P2: đối tượng user hợp lệ | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-374-BB-01` | Phân hoạch | schedule: P2 (attendee_signup=False); user: P1 | Stub Submission.objects.filter, annotate_requires_signup, apply_signup_capacity_changes | apply_signup_capacity_defaults(schedule_flag_off, user=None) | Trả về None, không truy vấn Submission và không gọi apply_signup_capacity_changes | Đúng như kết quả mong đợi | **Pass** |
| `V2-374-BB-02` | Phân hoạch | schedule: P1 (attendee_signup=True); user: P1 (None) | Stub queryset trả về [sub1(room_capacity=50)], stub apply_signup_capacity_changes | apply_signup_capacity_defaults(schedule_flag_on, user=None) | Gọi apply_signup_capacity_changes(schedule.event, [(sub1, 50)], user=None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-374-BB-03` | Phân hoạch | schedule: P1 (attendee_signup=True); user: P2 (user) | Stub queryset trả về [sub1(room_capacity=30), sub2(room_capacity=80)] | apply_signup_capacity_defaults(schedule_flag_on, user=user) | Gọi apply_signup_capacity_changes(schedule.event, [(sub1, 30), (sub2, 80)], user=user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-374-BB-04` | Phân hoạch | schedule: P3 (None); user: P1 | — | apply_signup_capacity_defaults(None) | Ném AttributeError | Đúng như kết quả mong đợi | **Pass** |
