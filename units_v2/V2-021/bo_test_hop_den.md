# Kiểm thử Hộp đen hợp nhất — V2-021 (`post_create_event`)

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_021_post_create_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Display_settings | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số khoá truthy: 0, 1, 2 (0 → không save; ≥1 → save) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Deadline, Event.logo, User.teams (quyền điều khiển).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Deadline | P1: None (không đổi cfp); P2: datetime naive hợp lệ | P3: kiểu không phải datetime (vd str) → TypeError |
| Display_settings | P1: None/{} (falsy); P2: dict có ≥1 value truthy; P3: dict toàn value falsy | — |
| Event.logo | P1: rỗng/None; P2: có file logo | — |
| User.teams (quyền điều khiển) | P1: user có team của organiser với all_events=True, can_change_event_settings=True, can_change_submissions=True; P2: không có team như vậy (thiếu 1 trong các cờ / organiser khác) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U140-BB-01` | Phân hoạch | deadline: P1; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event mới, không logo; user thuộc team của event.organiser với all_events=True, can_change_event_settings=True, can_change_submissions=True | deadline=None, display_settings=None | event.cfp.deadline không đổi; không gọi event.save(update_fields=['display_settings']); không gọi process_image; không tạo Team mới | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-02` | Phân hoạch | deadline: P2; display_settings: P2; event.logo: P2; user.teams (quyền điều khiển): P2 (team thiếu can_change_submissions) | event.timezone='Europe/Berlin'; event.logo có file ảnh; event.display_settings={'header_pattern':''}; user chỉ có team organiser all_events=True, can_change_event_settings=True, can_change_submissions=False | deadline=datetime(2027,1,1,12,0) (naive), display_settings={'header_pattern':'topo','imprint_url':''} | event.cfp.deadline == datetime(2027,1,1,12,0,tzinfo=event.tz) và cfp đã save; event.display_settings['header_pattern']=='topo', 'imprint_url' không bị ghi; event.save(update_fields=['display_settings']) gọi 1 lần; event.process_image('logo') gọi đúng 1 lần; tạo Team mới 'Team <event.name>' (can_change_event_settings=True, can_change_submissions=True), user là member, limit_events chứa event | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-03` | Phân hoạch | deadline: P1; display_settings: P3; event.logo: P1; user.teams (quyền điều khiển): P2 (team đủ quyền nhưng thuộc organiser khác) | event.display_settings ban đầu = X; không logo; user có team đủ cờ nhưng ở organiser khác | deadline=None, display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X, không gọi event.save(update_fields=['display_settings']); tạo 1 Team mới trong event.organiser (số team của organiser tăng 1), user là member | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-04` | Phân hoạch | deadline: P3; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event.timezone='Europe/Berlin'; user có team đủ quyền | deadline='2027-01-01', display_settings=None | TypeError (str.replace không nhận keyword tzinfo); cfp không đổi | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-05` | Biên | display_settings: P3 / 0 khoá truthy | event.display_settings ban đầu = X | display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X; không gọi event.save(update_fields=['display_settings']) | Đúng như kết quả mong đợi | **Pass** |
| `U140-BB-06` | Cận biên | display_settings: 1 khoá truthy | event.display_settings ban đầu = {'header_pattern':''} | display_settings={'header_pattern':'topo','imprint_url':None} | event.display_settings['header_pattern']=='topo'; event.save(update_fields=['display_settings']) gọi đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
