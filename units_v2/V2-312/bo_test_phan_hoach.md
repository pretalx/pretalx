# U363 · `TrackTable.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/cfp.py` (dòng 181–185)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U363_TrackTable___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `event.get_feature_flag('attendee_signup')`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.get_feature_flag('attendee_signup') | P1: True -> không thêm exclude; P2: False -> thêm 'attendee_signup_required' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U363-BB-01 | event.get_feature_flag('attendee_signup'): P1 | event feature_flags attendee_signup=True; trước đó đã tạo 1 TrackTable với flag False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' không có trong table.exclude (Meta.exclude của lớp không bị mutate); table.exclude là list | Đúng như kết quả mong đợi | Pass |
| U363-BB-02 | event.get_feature_flag('attendee_signup'): P2 | attendee_signup=False | TrackTable(data=qs, event=event, user=orga) | 'attendee_signup_required' có trong table.exclude | Đúng như kết quả mong đợi | Pass |
