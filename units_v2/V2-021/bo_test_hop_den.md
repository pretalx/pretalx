# Bộ kiểm thử Hộp đen hợp nhất — V2-021 (`post_create_event`)

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_021_post_create_event.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `display_settings` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số khoá truthy: 0, 1, 2 (0 → không save; ≥1 → save).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `deadline`, `event.logo`, `user.teams (quyền điều khiển)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `deadline` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: None (không đổi cfp); P2: datetime naive hợp lệ | P3: kiểu không phải datetime (vd str) → TypeError | Không có biên số – chỉ phân hoạch |
| `display_settings` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None/{} (falsy); P2: dict có ≥1 value truthy; P3: dict toàn value falsy | - | số khoá truthy: 0, 1, 2 (0 → không save; ≥1 → save) |
| `event.logo` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: rỗng/None; P2: có file logo | - | Không có biên số – chỉ phân hoạch |
| `user.teams (quyền điều khiển)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: user có team của organiser với all_events=True, can_change_event_settings=True, can_change_submissions=True; P2: không có team như vậy (thiếu 1 trong các cờ / organiser khác) | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U140-BB-01` | Phân hoạch | deadline: P1; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event mới, không logo; user thuộc team của event.organiser với all_events=True, can_change_event_settings=True, can_change_submissions=True | deadline=None, display_settings=None | event.cfp.deadline không đổi; không gọi event.save(update_fields=['display_settings']); không gọi process_image; không tạo Team mới | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-02` | Phân hoạch | deadline: P2; display_settings: P2; event.logo: P2; user.teams (quyền điều khiển): P2 (team thiếu can_change_submissions) | event.timezone='Europe/Berlin'; event.logo có file ảnh; event.display_settings={'header_pattern':''}; user chỉ có team organiser all_events=True, can_change_event_settings=True, can_change_submissions=False | deadline=datetime(2027,1,1,12,0) (naive), display_settings={'header_pattern':'topo','imprint_url':''} | event.cfp.deadline == datetime(2027,1,1,12,0,tzinfo=event.tz) và cfp đã save; event.display_settings['header_pattern']=='topo', 'imprint_url' không bị ghi; event.save(update_fields=['display_settings']) gọi 1 lần; event.process_image('logo') gọi đúng 1 lần; tạo Team mới 'Team <event.name>' (can_change_event_settings=True, can_change_submissions=True), user là member, limit_events chứa event | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-03` | Phân hoạch | deadline: P1; display_settings: P3; event.logo: P1; user.teams (quyền điều khiển): P2 (team đủ quyền nhưng thuộc organiser khác) | event.display_settings ban đầu = X; không logo; user có team đủ cờ nhưng ở organiser khác | deadline=None, display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X, không gọi event.save(update_fields=['display_settings']); tạo 1 Team mới trong event.organiser (số team của organiser tăng 1), user là member | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-04` | Phân hoạch | deadline: P3; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event.timezone='Europe/Berlin'; user có team đủ quyền | deadline='2027-01-01', display_settings=None | TypeError (str.replace không nhận keyword tzinfo); cfp không đổi | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-05` | Biên | display_settings: P3 / 0 khoá truthy | event.display_settings ban đầu = X | display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X; không gọi event.save(update_fields=['display_settings']) | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-06` | Cận biên | display_settings: 1 khoá truthy | event.display_settings ban đầu = {'header_pattern':''} | display_settings={'header_pattern':'topo','imprint_url':None} | event.display_settings['header_pattern']=='topo'; event.save(update_fields=['display_settings']) gọi đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
