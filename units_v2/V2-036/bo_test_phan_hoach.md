# U065 · `EventDashboardView.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 314–466)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U065_EventDashboardView_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `ngày hôm nay so với event.date_from/date_to`, `Input [self] → talk_count / accepted_count / confirmed_count`, `Input [self] → submission_count`, `Input [self] → speaker_count`, `priority của tile (sắp xếp)`, `Input [self] → can_change_settings & is_public`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`ngày hôm nay so với event.date_from/date_to`, `Input [self] → talk_count / accepted_count / confirmed_count`, `Input [self] → submission_count`, `Input [self] → speaker_count`, `priority của tile (sắp xếp)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| ngày hôm nay so với event.date_from/date_to | P1: trước date_from -> tile đếm ngược; P2: trong khoảng (sự kiện nhiều ngày) -> running_day; P3: sau date_to -> tile 'since end'; P4: sự kiện 1 ngày và hôm nay = ngày đó -> không gì | - | (date_from 2026-06-10, date_to 2026-06-12) today: 06-08, 06-09 (from-1), 06-10 (from), 06-11 (from+1/nom), 06-12 (to), 06-13 (to+1) |
| Input [self] → talk_count / accepted_count / confirmed_count | P1: talk>0; P2: talk=0, accepted>0; P3: cả hai 0 -> không tile sessions | - | accepted: 0, 1 |
| Input [self] → submission_count | P1: 0 -> không tile; P2: >=1 | - | 0, 1 |
| Input [self] → speaker_count | P1: >=1 -> tile speakers; P2: 0 -> tile submitters | - | 0, 1 |
| Input [self] → can_change_settings & is_public | P1: có quyền và chưa public -> activation_blockers; P2: khác -> [] | - | không có biên số – chỉ phân hoạch |
| priority của tile (sắp xếp) | P1: có priority > 0; P2: priority thiếu/None -> 100 | P3: priority 0 (bị 'or 100' coi là 100) | 0, 10, 100 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U065-BB-01 | ngày hôm nay so với event.date_from/date_to: P1; talk_count / accepted_count / confirmed_count: P1; submission_count: P2; speaker_count: P1; can_change_settings & is_public: P1; priority của tile (sắp xếp): P1 | event 2026-06-10..06-12 chưa public; mock now=2026-06-01; 5 talk được lên lịch (confirmed 5, accepted 0), 5 submission; 3 speaker; user có event.update_event; plugin tile priority 20 | GET dashboard event | tiles có {'large':9,'small':'days until event start','priority':10}; tile sessions large 5 priority 55, legend unconfirmed count 0 color 'neutral', confirmed count 5 color 'success'; tile proposals large 5 priority 60; tile speakers large 3 priority 56; context['activation_blockers']==activation_blockers(event, check=True, request)[0]; tiles sắp tăng dần theo priority (plugin 20 đứng sau tile 10) | Đúng như kết quả mong đợi | Pass |
| U065-BB-02 | ngày hôm nay so với event.date_from/date_to: P2; talk_count / accepted_count / confirmed_count: P2; can_change_settings & is_public: P2; priority của tile (sắp xếp): P2 | event 06-10..06-12 đã public; mock now=2026-06-11; talk_count 0, accepted 2, confirmed 1; plugin tile không có priority | GET dashboard event | running_day==2; running_day_total==3; không có tile đếm ngược/since; tile sessions large 3 (accepted+confirmed), legend unconfirmed color 'danger'; context['activation_blockers']==[]; tile plugin không priority xếp cuối (coi là 100) | Đúng như kết quả mong đợi | Pass |
| U065-BB-03 | ngày hôm nay so với event.date_from/date_to: P3; talk_count / accepted_count / confirmed_count: P3; submission_count: P1; speaker_count: P2 | event 06-10..06-12; mock now=2026-06-20; event không có submission, không speaker | GET dashboard event | tile {'large':8,'small':'days since event end','priority':80}; không có tile sessions/proposals; có tile submitters (large 0, priority 60) | Đúng như kết quả mong đợi | Pass |
| U065-BB-04 | ngày hôm nay so với event.date_from/date_to: P4 | event 1 ngày date_from=date_to=2026-06-10; mock now=06-10 | GET dashboard event | Không có tile đếm ngược/since; không có khóa running_day | Đúng như kết quả mong đợi | Pass |
| U065-BB-05 | priority của tile (sắp xếp): P3 | plugin tile priority 0 | GET dashboard event | Mong đợi tile priority 0 đứng đầu (theo chú thích '0 is the first tile'); thực tế xếp như 100 do 'tile.get("priority") or 100' [NGHI LỖI: priority 0 bị coi là 100] | XFAIL (NGHI LỖI: priority 0 bị coi là 100) | XFAIL |
