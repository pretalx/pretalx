# Kiểm thử Hộp đen hợp nhất — V2-021 (`post_create_event`)

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_021_post_create_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số khoá có giá trị trong display_settings | Số lượng phần tử (bước nhảy 1) | 2 khoá | 0, 1, 2 khoá (không thể < 0; 0 không lưu, ≥1 có lưu) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Hạn nộp bài (deadline), Ảnh đại diện sự kiện (event.logo), Quyền điều khiển của người dùng (user.teams).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Hạn nộp bài (deadline) | P1: None (không đổi hạn nộp); P2: ngày giờ hợp lệ không kèm múi giờ | P3: kiểu không phải ngày giờ (vd chuỗi) → TypeError |
| Số khoá có giá trị trong display_settings | P1: None hoặc rỗng; P2: có từ 1 khoá có giá trị trở lên; P3: tất cả khoá đều rỗng/None | — |
| Ảnh đại diện sự kiện (event.logo) | P1: không có ảnh; P2: có tệp ảnh | — |
| Quyền điều khiển của người dùng (user.teams) | P1: có nhóm thuộc đơn vị với đủ 3 quyền (tất cả sự kiện, sửa cài đặt sự kiện, sửa bài nộp); P2: không có nhóm đủ quyền hoặc thuộc đơn vị khác | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-021-BB-01` | Phân hoạch | deadline: P1; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event mới, không logo; user thuộc team của event.organiser với all_events=True, can_change_event_settings=True, can_change_submissions=True | deadline=None, display_settings=None | event.cfp.deadline không đổi; không gọi event.save(update_fields=['display_settings']); không gọi process_image; không tạo Team mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-02` | Phân hoạch | deadline: P2; display_settings: P2; event.logo: P2; user.teams (quyền điều khiển): P2 (team thiếu can_change_submissions) | event.timezone='Europe/Berlin'; event.logo có file ảnh; event.display_settings={'header_pattern':''}; user chỉ có team organiser all_events=True, can_change_event_settings=True, can_change_submissions=False | deadline=datetime(2027,1,1,12,0) (naive), display_settings={'header_pattern':'topo','imprint_url':''} | event.cfp.deadline == datetime(2027,1,1,12,0,tzinfo=event.tz) và cfp đã save; event.display_settings['header_pattern']=='topo', 'imprint_url' không bị ghi; event.save(update_fields=['display_settings']) gọi 1 lần; event.process_image('logo') gọi đúng 1 lần; tạo Team mới 'Team <event.name>' (can_change_event_settings=True, can_change_submissions=True), user là member, limit_events chứa event | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-03` | Phân hoạch | deadline: P1; display_settings: P3; event.logo: P1; user.teams (quyền điều khiển): P2 (team đủ quyền nhưng thuộc organiser khác) | event.display_settings ban đầu = X; không logo; user có team đủ cờ nhưng ở organiser khác | deadline=None, display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X, không gọi event.save(update_fields=['display_settings']); tạo 1 Team mới trong event.organiser (số team của organiser tăng 1), user là member | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-04` | Phân hoạch | deadline: P3; display_settings: P1; event.logo: P1; user.teams (quyền điều khiển): P1 | event.timezone='Europe/Berlin'; user có team đủ quyền | deadline='2027-01-01', display_settings=None | TypeError (str.replace không nhận keyword tzinfo); cfp không đổi | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-05` | Biên | display_settings: 0 khoá có giá trị (P3) | event.display_settings ban đầu = X | display_settings={'header_pattern':'','imprint_url':None} | display_settings giữ nguyên X; không gọi event.save(update_fields=['display_settings']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-06` | Cận biên | display_settings: 1 khoá có giá trị | event.display_settings ban đầu = {'header_pattern':''} | display_settings={'header_pattern':'topo','imprint_url':None} | event.display_settings['header_pattern']=='topo'; event.save(update_fields=['display_settings']) gọi đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-021-BB-07` | Cận biên | display_settings: 2 khoá có giá trị | event.display_settings ban đầu = {'header_pattern':''} | display_settings={'header_pattern':'topo','imprint_url':'https://example.org'} | Cập nhật cả header_pattern và imprint_url; event.save(update_fields=['display_settings']) gọi đúng 1 lần | Đúng như kết quả mong đợi | **Pass** |
