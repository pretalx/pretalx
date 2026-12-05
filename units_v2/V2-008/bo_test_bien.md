# U014 · `ScheduleData.data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/interfaces/exporters.py` (dòng 65–147)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U014_ScheduleData_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `số ngày event (date_to - date_from + 1)`, `talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from)`, `ngày của talk so với khoảng event`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `self.with_accepted`, `self.talks_filter`, `with_resources / with_tags / flag attendee_signup`, `talk.start / talk.room`, `talk.submission & with_breaks`, `room.position`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `số ngày event (date_to - date_from + 1)` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số ngày: 1, 2, 3 | Xét biên mạnh (OFAT) |
| `talk.local_start.hour (gán về ngày trước nếu <3 và không phải date_from)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | hour: 02:59, 03:00, 03:01; mốc DAY_START_HOUR 04:00 | Xét biên mạnh (OFAT) |
| `ngày của talk so với khoảng event` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | date_from-1, date_from, date_to, date_to+1 | Xét biên mạnh (OFAT) |
| `self.with_accepted` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `self.talks_filter` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `with_resources / with_tags / flag attendee_signup` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `talk.start / talk.room` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `talk.submission & with_breaks` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `room.position` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U014-BB-07 | Biên | so_ngay: 3 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; không talk | ScheduleData(event, schedule).data | 3 phần tử index 1..3; ngày 1 start=2026-06-10 04:00+02:00, end=2026-06-11 03:59+02:00; rooms []; first_start/last_end None | Đúng như kết quả mong đợi | Pass |
| U014-BB-08 | Biên | so_ngay: 1 | date_from=date_to=2026-06-10 | data | Đúng 1 phần tử index 1 | Đúng như kết quả mong đợi | Pass |
| U014-BB-09 | Biên | hour: 03:00 ngày 2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk local 2026-06-11 03:00; data | Đặc tả hợp lý: thuộc ngày 1 (vì ngày 1 end=06-11 03:59, DAY_START_HOUR=4); thực tế gán ngày 2 [NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00–03:59 rơi vào ngày sau] | XFAIL (NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00 rơi vào ngày sau) | XFAIL |
| U014-BB-10 | Biên | ngay: P1 / date_from | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-10 10:00; data | Có trong ngày index 1 | Đúng như kết quả mong đợi | Pass |
| U014-BB-11 | Biên | ngay: P1 / date_to | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-12 10:00; data | Có trong ngày index 3 | Đúng như kết quả mong đợi | Pass |
| U014-BB-12 | Cận biên | so_ngay: 2 | Event date_from=2026-06-10, date_to=2026-06-11 | data | Đúng 2 phần tử index 1, 2 | Đúng như kết quả mong đợi | Pass |
| U014-BB-13 | Cận biên | hour: 02:59 ngày 2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk local 2026-06-11 02:59; data | Gán về ngày 2026-06-10 (index 1) | Đúng như kết quả mong đợi | Pass |
| U014-BB-14 | Cận biên | hour: 03:01 ngày 2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk local 2026-06-11 03:01; data | Đặc tả hợp lý: thuộc ngày 1 (trước 04:00); thực tế gán ngày 2026-06-11 (index 2) [NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:00–03:59 rơi vào ngày sau] | XFAIL (NGHI LỖI: mốc hour<3 lệch với DAY_START_HOUR=4, talk 03:01 rơi vào ngày sau) | XFAIL |
| U014-BB-15 | Cận biên | ngay: P2 / date_from-1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-09 10:00; data | Bị bỏ qua | Đúng như kết quả mong đợi | Pass |
| U014-BB-16 | Cận biên | ngay: P3 / date_to+1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | Talk 2026-06-13 10:00; data | Bị bỏ qua (không có day_data) | Đúng như kết quả mong đợi | Pass |
