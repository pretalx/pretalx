# Bộ kiểm thử Hộp đen hợp nhất — V2-128 (`draw_schedule_list`)

- **File nguồn:** `src/pretalx/agenda/views/ascii.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_128_draw_schedule_list.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `data` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(data)` = 0, 1, 2; số talk trong 1 ngày = 0, 1, 2.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `data` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng []; P2: có ngày nhưng không có talk nào (rooms=[] hoặc thiếu key talks/rỗng); P3: có ngày chứa talk có submission (có diễn giả); P4: có ngày chứa talk có submission không có diễn giả (display_speaker_names=''); P5: có ngày chứa talk không có submission (break/slot dùng description); P6: nhiều talk ở nhiều phòng chưa sắp xếp theo start | Không xét kiểu sai ngoài hợp đồng | `len(data)` = 0, 1, 2; số talk trong 1 ngày = 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-128-BB-01` | Phân hoạch | data: P1 | Không | draw_schedule_list([]) |  | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-02` | Phân hoạch | data: P2 | Ngày có 2 phòng: 1 phòng không có key talks, 1 phòng talks=[] | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{}, {'talks': []}]}]) | " (không in tiêu đề ngày) | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-03` | Phân hoạch | data: P3 | Talk có submission (title='Opening', display_speaker_names='Alice', content_locale='en'), room.name='Main', start=09:30 | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{'talks': [talk]}]}]) | \n\033[33m2025-05-01\033[0m\n* \033[33m09:30\033[0m Opening, Alice (en); in Main\n | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-04` | Phân hoạch | data: P4 | Talk có submission với display_speaker_names='' | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{'talks': [talk_no_speaker]}]}]) | Chuỗi chứa 'No speakers' ở vị trí diễn giả | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-05` | Phân hoạch | data: P5 | Talk có submission=None, description='Coffee Break', room.name='Lobby', start=11:00 | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{'talks': [break_slot]}]}]) | \n\033[33m2025-05-01\033[0m\n* \033[33m11:00\033[0m Coffee Break in Lobby\n | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-06` | Phân hoạch | data: P6 | 2 phòng có talk lúc 14:00 (phòng A) và 10:00 (phòng B) | draw_schedule_list([{'start': date(2025, 5, 1), 'rooms': [{'talks': [talk_14]}, {'talks': [talk_10]}]}]) | Dòng talk 10:00 xuất hiện trước dòng talk 14:00 | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-07` | Biên | len(data) == 0 (biên dưới vòng lặp ngày) | Danh sách ngày rỗng | draw_schedule_list([]) |  | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-08` | Cận biên | len(data) == 1 (1 ngày có 1 talk) | 1 ngày với 1 talk hợp lệ | draw_schedule_list([day1]) | Chuỗi có đúng 1 tiêu đề ngày và 1 dòng talk | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-09` | Cận biên | len(data) == 2 (2 ngày liên tiếp đều có talk) | 2 ngày 2025-05-01 và 2025-05-02, mỗi ngày 1 talk | draw_schedule_list([day1, day2]) | Chuỗi có đủ 2 tiêu đề ngày và 2 dòng talk theo thứ tự ngày | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-10` | Biên | len(talks) == 0 trong 1 ngày | 1 ngày có rooms=[{'talks': []}] | draw_schedule_list([empty_day]) | " (bỏ qua ngày không có talk) | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-11` | Cận biên | len(talks) == 1 trong 1 ngày | 1 ngày có đúng 1 talk | draw_schedule_list([one_talk_day]) | In tiêu đề ngày và đúng 1 dòng talk | Đúng như kết quả mong đợi | **Pass** |
| `V2-128-BB-12` | Cận biên | len(talks) == 2 trong 1 ngày | 1 ngày có 2 talk (15:00 và 09:00) | draw_schedule_list([two_talk_day]) | In tiêu đề ngày và 2 dòng talk đã sắp xếp (09:00 trước 15:00) | Đúng như kết quả mong đợi | **Pass** |
