# U065 · `EventDashboardView.get_context_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 314–466)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U065_EventDashboardView_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `ngày hôm nay so với event.date_from/date_to`, `Input [self] → talk_count / accepted_count / confirmed_count`, `Input [self] → submission_count`, `Input [self] → speaker_count`, `priority của tile (sắp xếp)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `Input [self] → can_change_settings & is_public`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `ngày hôm nay so với event.date_from/date_to` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | (date_from 2026-06-10, date_to 2026-06-12) today: 06-08, 06-09 (from-1), 06-10 (from), 06-11 (from+1/nom), 06-12 (to), 06-13 (to+1) | Xét biên mạnh (OFAT) |
| `Input [self] → talk_count / accepted_count / confirmed_count` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | accepted: 0, 1 | Xét biên mạnh (OFAT) |
| `Input [self] → submission_count` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1 | Xét biên mạnh (OFAT) |
| `Input [self] → speaker_count` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1 | Xét biên mạnh (OFAT) |
| `priority của tile (sắp xếp)` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 10, 100 | Xét biên mạnh (OFAT) |
| `Input [self] → can_change_settings & is_public` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U065-BB-06 | Biên | ngày: 06-10 (from) | event 06-10..06-12; mock now=2026-06-10 | GET dashboard event | Không có tile đếm ngược; running_day==1; running_day_total==3 | Đúng như kết quả mong đợi | Pass |
| U065-BB-07 | Biên | ngày: 06-12 (to) | mock now=2026-06-12 | GET dashboard event | running_day==3; không có tile 'since end' | Đúng như kết quả mong đợi | Pass |
| U065-BB-08 | Biên | talk: P3; submission: 0; speaker: 0 | event không có submission nào; 0 mail đã gửi | GET dashboard event | Không có tile sessions/proposals; có tile submitters (large 0, priority 60) và tile 'sent emails' large 0 priority 80 | Đúng như kết quả mong đợi | Pass |
| U065-BB-09 | Cận biên | ngày: 06-08 (from-2) | mock now()=2026-06-08 12:00 (tz event) | GET dashboard event | tiles có {'large':2,'small':'days until event start','priority':10}; không có running_day | Đúng như kết quả mong đợi | Pass |
| U065-BB-10 | Cận biên | ngày: 06-09 (from-1) | mock now=2026-06-09 | GET dashboard event | tile large 1, small số ít 'day until event start' | Đúng như kết quả mong đợi | Pass |
| U065-BB-11 | Cận biên | ngày: 06-11 (from+1) | mock now=2026-06-11 | GET dashboard event | running_day==2; running_day_total==3 | Đúng như kết quả mong đợi | Pass |
| U065-BB-12 | Cận biên | ngày: 06-13 (to+1) | mock now=2026-06-13 | GET dashboard event | tile {'large':1,'small':'day since event end','priority':80}; không có running_day | Đúng như kết quả mong đợi | Pass |
| U065-BB-13 | Cận biên | talk: P2 (accepted 1) | talk_count 0; accepted 1; confirmed 0 | GET dashboard event | Tile sessions large 1; legend unconfirmed color 'danger'; small mong đợi 'session' số ít, thực tế 'sessions' vì ngettext dùng talk_count=0 [NGHI LỖI: số ít/nhiều tính theo talk_count chứ không theo giá trị large] | XFAIL (NGHI LỖI: số ít/nhiều theo talk_count chứ không theo large) | XFAIL |
| U065-BB-14 | Cận biên | submission: 1 | 1 submission rejected | GET dashboard event | Tile proposals large 1 priority 60; legend accepted 0, rejected 1 | Đúng như kết quả mong đợi | Pass |
| U065-BB-15 | Cận biên | speaker: 1 | 1 speaker có session được chấp nhận | GET dashboard event | Tile speakers large 1, url speakers + '?role=speaker', priority 56; không có tile submitters | Đúng như kết quả mong đợi | Pass |
