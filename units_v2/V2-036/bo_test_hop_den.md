# Kiểm thử Hộp đen hợp nhất — V2-036 (`EventDashboardView.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_036_EventDashboardView_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Ngày hiện tại (today) | Ngày (bước nhảy 1 ngày) | 2026-06-11 | Với sự kiện 2026-06-10..2026-06-12: mốc đầu (06-09, 06-10, 06-11), mốc cuối (06-11, 06-12, 06-13) |
| Số buổi đã lên lịch (talk_count) | Số lượng phần tử (bước nhảy 1) | 5 buổi | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số bài được chấp nhận (accepted_count) | Số lượng phần tử (bước nhảy 1) | 2 bài | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số bài nộp (submission_count) | Số lượng phần tử (bước nhảy 1) | 5 bài | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Số diễn giả (speaker_count) | Số lượng phần tử (bước nhảy 1) | 3 diễn giả | Mốc rỗng 0: 0, 1 (không thể < 0) |
| Độ ưu tiên của ô plugin (priority) | Số nguyên (bước nhảy 1) | 20 | Mốc đầu 0 (thang 0..100): 0, 1 (không xét < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Số ngày diễn ra sự kiện, Quyền sửa cài đặt sự kiện (can_change_settings), Trạng thái công khai của sự kiện (event.is_public).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Ngày hiện tại (today) | P1: Trước ngày bắt đầu sự kiện → ô đếm ngược; P2: Trong thời gian diễn ra sự kiện; P3: Sau ngày kết thúc → ô đếm ngày đã qua | — |
| Số ngày diễn ra sự kiện | P1: Sự kiện nhiều ngày (date_to > date_from) → có running_day; P2: Sự kiện 1 ngày (date_to == date_from) → không có running_day | — |
| Số buổi đã lên lịch (talk_count) | P1: Có ít nhất 1 buổi (>= 1) → hiện ô sessions theo talk_count; P2: Bằng 0 | — |
| Số bài được chấp nhận (accepted_count) | P1: Có ít nhất 1 bài (>= 1) → hiện ô sessions và chú giải unconfirmed màu danger; P2: Bằng 0 | — |
| Số bài nộp (submission_count) | P1: Bằng 0 → không hiện ô proposals; P2: Có ít nhất 1 bài (>= 1) → hiện ô proposals | — |
| Số diễn giả (speaker_count) | P1: Có ít nhất 1 diễn giả (>= 1) → hiện ô speakers; P2: Bằng 0 → hiện ô submitters | — |
| Quyền sửa cài đặt sự kiện (can_change_settings) | P1: Có quyền (True); P2: Không có quyền (False) | — |
| Trạng thái công khai của sự kiện (event.is_public) | P1: Chưa công khai (False) → tính activation_blockers khi có quyền sửa; P2: Đã công khai (True) → activation_blockers rỗng | — |
| Độ ưu tiên của ô plugin (priority) | P1: Số nguyên dương (> 0); P2: Thiếu hoặc None → xếp như 100 | P3: Bằng 0 (bị biểu thức 'or 100' xếp như 100) |

## 3. Bảng Test Case Hộp đen hợp nhất (17 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-036-BB-01` | Phân hoạch | today: P1; số ngày: P1; talk_count: P1; accepted_count: P2; submission_count: P2; speaker_count: P1; can_change_settings: P1; is_public: P1; priority: P1 | event 2026-06-10..06-12 chưa công khai; today=2026-06-01; 5 talk đã lên lịch (confirmed 5, accepted 0), 5 bài nộp; 3 diễn giả; có quyền sửa; ô plugin priority 20 | GET dashboard event | Ô đếm ngược large 9 priority 10; ô sessions large 5 priority 55 (unconfirmed 0 neutral, confirmed 5 success); ô proposals large 5 priority 60; ô speakers large 3 priority 56; có activation_blockers; các ô sắp tăng dần theo priority | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-02` | Phân hoạch | today: P2; số ngày: P1; talk_count: P2; accepted_count: P1; is_public: P2; priority: P2 | event 06-10..06-12 đã công khai; today=2026-06-11; talk_count 0, accepted 2, confirmed 1; ô plugin không có priority | GET dashboard event | running_day==2; running_day_total==3; không có ô đếm ngược/đã qua; ô sessions large 3 (accepted+confirmed), unconfirmed màu danger; activation_blockers==[]; ô plugin xếp cuối (100) | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-03` | Phân hoạch | today: P3; talk_count: P2; accepted_count: P2; submission_count: P1; speaker_count: P2 | event 06-10..06-12; today=2026-06-20; không có bài nộp, không diễn giả | GET dashboard event | Ô {'large':8,'small':'days since event end','priority':80}; không có ô sessions/proposals; có ô submitters (large 0, priority 60) | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-04` | Phân hoạch | today: P2; số ngày: P2 | sự kiện 1 ngày date_from=date_to=2026-06-10; today=2026-06-10 | GET dashboard event | Không có ô đếm ngược/đã qua; không có khóa running_day | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-05` | Biên | priority: mốc biên 0 (P3) | ô plugin có priority 0 | GET dashboard event | Mong đợi ô priority 0 đứng đầu; thực tế xếp như 100 do 'tile.get("priority") or 100' [NGHI LỖI: priority 0 bị coi là 100] | Fail (NGHI LỖI: priority 0 bị coi là 100) | **Fail** |
| `V2-036-BB-06` | Biên | today: mốc đầu 2026-06-10 (date_from) | event 06-10..06-12; today=2026-06-10 | GET dashboard event | Không có ô đếm ngược; running_day==1; running_day_total==3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-07` | Biên | today: mốc cuối 2026-06-12 (date_to) | event 06-10..06-12; today=2026-06-12 | GET dashboard event | running_day==3; không có ô 'since end' | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-08` | Biên | talk_count: 0; accepted_count: 0; submission_count: 0; speaker_count: 0 | event không có bài nộp nào; 0 thư đã gửi | GET dashboard event | Không có ô sessions/proposals; có ô submitters (large 0, priority 60) và ô 'sent emails' large 0 priority 80 | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-09` | Cận biên | today: 2026-06-08 (date_from - 2) | today=2026-06-08 | GET dashboard event | Ô {'large':2,'small':'days until event start','priority':10}; không có running_day | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-10` | Cận biên | today: cận biên dưới 2026-06-09 (date_from - 1) | today=2026-06-09 | GET dashboard event | Ô large 1, small số ít 'day until event start' | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-11` | Cận biên | today: cận biên trên/giữa 2026-06-11 (date_from + 1 / date_to - 1) | today=2026-06-11 | GET dashboard event | running_day==2; running_day_total==3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-12` | Cận biên | today: cận biên trên 2026-06-13 (date_to + 1) | today=2026-06-13 | GET dashboard event | Ô {'large':1,'small':'day since event end','priority':80}; không có running_day | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-13` | Cận biên | accepted_count: 1 (talk_count=0) | talk_count 0; accepted 1; confirmed 0 | GET dashboard event | Ô sessions large 1; unconfirmed màu danger; mong đợi small 'session' số ít, thực tế 'sessions' vì ngettext dùng talk_count=0 [NGHI LỖI: số ít/nhiều theo talk_count chứ không theo large] | Fail (NGHI LỖI: số ít/nhiều theo talk_count chứ không theo large) | **Fail** |
| `V2-036-BB-14` | Cận biên | submission_count: 1 | 1 bài nộp trạng thái rejected | GET dashboard event | Ô proposals large 1 priority 60; chú giải accepted 0, rejected 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-15` | Cận biên | speaker_count: 1 | 1 diễn giả có buổi được lên lịch | GET dashboard event | Ô speakers large 1, url speakers + '?role=speaker', priority 56; không có ô submitters | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-16` | Cận biên | talk_count: 1 (accepted_count=0) | 1 buổi đã lên lịch (confirmed 1, accepted 0) | GET dashboard event | Ô session large 1 priority 55; chú giải confirmed 1 (success), unconfirmed 0 (neutral) | Đúng như kết quả mong đợi | **Pass** |
| `V2-036-BB-17` | Cận biên | priority: cận biên trên 1 | ô plugin có priority 1 | GET dashboard event | Ô plugin priority 1 đứng đầu danh sách tiles | Đúng như kết quả mong đợi | **Pass** |
