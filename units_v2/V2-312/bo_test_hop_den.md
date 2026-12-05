# Bộ kiểm thử Hộp đen hợp nhất — V2-312 (`TrackTable.__init__`)

- **File nguồn:** `src/pretalx/orga/tables/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_312_TrackTable___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event.get_feature_flag('attendee_signup')`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.get_feature_flag('attendee_signup')` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: True -> không thêm exclude; P2: False -> thêm 'attendee_signup_required' | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U363-BB-01` | Phân hoạch | event.get_feature_flag('attendee_signup'): P1 | event feature_flags attendee_signup=True; trước đó đã tạo 1 TrackTable với flag False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' không có trong table.exclude (Meta.exclude của lớp không bị mutate); table.exclude là list | Đúng như kết quả mong đợi | **Pass** |
| `U363-BB-02` | Phân hoạch | event.get_feature_flag('attendee_signup'): P2 | attendee_signup=False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' có trong table.exclude | Đúng như kết quả mong đợi | **Pass** |
