# U140 · `post_create_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/event.py` (dòng 54–84)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U140_post_create_event.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `display_settings`, `deadline`, `event.logo`, `user.teams (quyền điều khiển)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`display_settings`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| deadline | P1: None (không đổi cfp); P2: datetime naive hợp lệ | P3: kiểu không phải datetime (vd str) → TypeError | không có biên số – chỉ phân hoạch |
| display_settings | P1: None/{} (falsy); P2: dict có ≥1 value truthy; P3: dict toàn value falsy | - | số khoá truthy: 0, 1, 2 (0 → không save; ≥1 → save) |
| event.logo | P1: rỗng/None; P2: có file logo | - | không có biên số – chỉ phân hoạch |
| user.teams (quyền điều khiển) | P1: user có team của organiser với all_events=True, can_change_event_settings=True, can_change_submissions=True; P2: không có team như vậy (thiếu 1 trong các cờ / organiser khác) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U140-BB-01 | deadline: P1; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event mới, không logo; user thuộc team của event.organiser với all_events=True, can_change_event_settings=True, can_change_submissions=True | deadline=None, display_settings=None | event.cfp.deadline không đổi; không gọi event.save(update_fields=['display_settings']); không gọi process_image; không tạo Team mới | Đúng như kết quả mong đợi | Pass |
| U140-BB-02 | deadline: P2; display_settings: P2; event.logo: P2; user.teams (quyền điều khiển): P2 (team thiếu can_change_submissions) | event.timezone='Europe/Berlin'; event.logo có file ảnh; event.display_settings={'header_pattern':''}; user chỉ có team organiser all_events=True, can_change_event_settings=True, can_change_submissions=False | deadline=datetime(2027,1,1,12,0) (naive), display_settings={'header_pattern':'topo','imprint_url':''} | event.cfp.deadline == datetime(2027,1,1,12,0,tzinfo=event.tz) và cfp đã save; event.display_settings['header_pattern']=='topo', 'imprint_url' không bị ghi; event.save(update_fields=['display_settings']) gọi 1 lần; event.process_image('logo') gọi đúng 1 lần; tạo Team mới 'Team <event.name>' (can_change_event_settings=True, can_change_submissions=True), user là member, limit_events chứa event | Đúng như kết quả mong đợi | Pass |
| U140-BB-03 | deadline: P1; display_settings: P3; event.logo: P1; user.teams (quyền điều khiển): P2 (team đủ quyền nhưng thuộc organiser khác) | event.display_settings ban đầu = X; không logo; user có team đủ cờ nhưng ở organiser khác | deadline=None, display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X, không gọi event.save(update_fields=['display_settings']); tạo 1 Team mới trong event.organiser (số team của organiser tăng 1), user là member | Đúng như kết quả mong đợi | Pass |
| U140-BB-04 | deadline: P3; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event.timezone='Europe/Berlin'; user có team đủ quyền | deadline='2027-01-01', display_settings=None | TypeError (str.replace không nhận keyword tzinfo); cfp không đổi | Đúng như kết quả mong đợi | Pass |
