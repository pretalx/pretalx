# Bộ kiểm thử Hộp đen hợp nhất — V2-036 (`EventDashboardView.get_context_data`)

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_036_EventDashboardView_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `ngày hôm nay so với event.date_from/date_to` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: (date_from 2026-06-10, date_to 2026-06-12) today: 06-08, 06-09 (from-1), 06-10 (from), 06-11 (from+1/nom), 06-12 (to), 06-13 (to+1).
  - `Input [self] → talk_count / accepted_count / confirmed_count` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: accepted: 0, 1.
  - `Input [self] → submission_count` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1.
  - `Input [self] → speaker_count` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1.
  - `priority của tile (sắp xếp)` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 10, 100.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Input [self] → can_change_settings & is_public`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `ngày hôm nay so với event.date_from/date_to` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: trước date_from -> tile đếm ngược; P2: trong khoảng (sự kiện nhiều ngày) -> running_day; P3: sau date_to -> tile 'since end'; P4: sự kiện 1 ngày và hôm nay = ngày đó -> không gì | - | (date_from 2026-06-10, date_to 2026-06-12) today: 06-08, 06-09 (from-1), 06-10 (from), 06-11 (from+1/nom), 06-12 (to), 06-13 (to+1) |
| `Input [self] → talk_count / accepted_count / confirmed_count` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: talk>0; P2: talk=0, accepted>0; P3: cả hai 0 -> không tile sessions | - | accepted: 0, 1 |
| `Input [self] → submission_count` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 0 -> không tile; P2: >=1 | - | 0, 1 |
| `Input [self] → speaker_count` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: >=1 -> tile speakers; P2: 0 -> tile submitters | - | 0, 1 |
| `Input [self] → can_change_settings & is_public` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có quyền và chưa public -> activation_blockers; P2: khác -> [] | - | Không có biên số – chỉ phân hoạch |
| `priority của tile (sắp xếp)` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: có priority > 0; P2: priority thiếu/None -> 100 | P3: priority 0 (bị 'or 100' coi là 100) | 0, 10, 100 |

## 3. Bảng Test Case Hộp đen hợp nhất (15 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U065-BB-01` | Phân hoạch | ngày hôm nay so với event.date_from/date_to: P1; talk_count / accepted_count / confirmed_count: P1; submission_count: P2; speaker_count: P1; can_change_settings & is_public: P1; priority của tile (sắp xếp): P1 | event 2026-06-10..06-12 chưa public; mock now=2026-06-01; 5 talk được lên lịch (confirmed 5, accepted 0), 5 submission; 3 speaker; user có event.update_event; plugin tile priority 20 | GET dashboard event | tiles có {'large':9,'small':'days until event start','priority':10}; tile sessions large 5 priority 55, legend unconfirmed count 0 color 'neutral', confirmed count 5 color 'success'; tile proposals large 5 priority 60; tile speakers large 3 priority 56; context['activation_blockers']==activation_blockers(event, check=True, request)[0]; tiles sắp tăng dần theo priority (plugin 20 đứng sau tile 10) | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-02` | Phân hoạch | ngày hôm nay so với event.date_from/date_to: P2; talk_count / accepted_count / confirmed_count: P2; can_change_settings & is_public: P2; priority của tile (sắp xếp): P2 | event 06-10..06-12 đã public; mock now=2026-06-11; talk_count 0, accepted 2, confirmed 1; plugin tile không có priority | GET dashboard event | running_day==2; running_day_total==3; không có tile đếm ngược/since; tile sessions large 3 (accepted+confirmed), legend unconfirmed color 'danger'; context['activation_blockers']==[]; tile plugin không priority xếp cuối (coi là 100) | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-03` | Phân hoạch | ngày hôm nay so với event.date_from/date_to: P3; talk_count / accepted_count / confirmed_count: P3; submission_count: P1; speaker_count: P2 | event 06-10..06-12; mock now=2026-06-20; event không có submission, không speaker | GET dashboard event | tile {'large':8,'small':'days since event end','priority':80}; không có tile sessions/proposals; có tile submitters (large 0, priority 60) | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-04` | Phân hoạch | ngày hôm nay so với event.date_from/date_to: P4 | event 1 ngày date_from=date_to=2026-06-10; mock now=06-10 | GET dashboard event | Không có tile đếm ngược/since; không có khóa running_day | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-05` | Phân hoạch | priority của tile (sắp xếp): P3 | plugin tile priority 0 | GET dashboard event | Mong đợi tile priority 0 đứng đầu (theo chú thích '0 is the first tile'); thực tế xếp như 100 do 'tile.get("priority") or 100' [NGHI LỖI: priority 0 bị coi là 100] | XFAIL (NGHI LỖI: priority 0 bị coi là 100) | **XFAIL** |
| `U065-BB-06` | Biên | ngày: 06-10 (from) | event 06-10..06-12; mock now=2026-06-10 | GET dashboard event | Không có tile đếm ngược; running_day==1; running_day_total==3 | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-07` | Biên | ngày: 06-12 (to) | mock now=2026-06-12 | GET dashboard event | running_day==3; không có tile 'since end' | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-08` | Biên | talk: P3; submission: 0; speaker: 0 | event không có submission nào; 0 mail đã gửi | GET dashboard event | Không có tile sessions/proposals; có tile submitters (large 0, priority 60) và tile 'sent emails' large 0 priority 80 | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-09` | Cận biên | ngày: 06-08 (from-2) | mock now()=2026-06-08 12:00 (tz event) | GET dashboard event | tiles có {'large':2,'small':'days until event start','priority':10}; không có running_day | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-10` | Cận biên | ngày: 06-09 (from-1) | mock now=2026-06-09 | GET dashboard event | tile large 1, small số ít 'day until event start' | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-11` | Cận biên | ngày: 06-11 (from+1) | mock now=2026-06-11 | GET dashboard event | running_day==2; running_day_total==3 | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-12` | Cận biên | ngày: 06-13 (to+1) | mock now=2026-06-13 | GET dashboard event | tile {'large':1,'small':'day since event end','priority':80}; không có running_day | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-13` | Cận biên | talk: P2 (accepted 1) | talk_count 0; accepted 1; confirmed 0 | GET dashboard event | Tile sessions large 1; legend unconfirmed color 'danger'; small mong đợi 'session' số ít, thực tế 'sessions' vì ngettext dùng talk_count=0 [NGHI LỖI: số ít/nhiều tính theo talk_count chứ không theo giá trị large] | XFAIL (NGHI LỖI: số ít/nhiều theo talk_count chứ không theo large) | **XFAIL** |
| `U065-BB-14` | Cận biên | submission: 1 | 1 submission rejected | GET dashboard event | Tile proposals large 1 priority 60; legend accepted 0, rejected 1 | Đúng như kết quả mong đợi | **Pass** |
| `U065-BB-15` | Cận biên | speaker: 1 | 1 speaker có session được chấp nhận | GET dashboard event | Tile speakers large 1, url speakers + '?role=speaker', priority 56; không có tile submitters | Đúng như kết quả mong đợi | **Pass** |
