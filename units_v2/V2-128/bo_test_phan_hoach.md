# V2-128 · `draw_schedule_list` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 14–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_128_draw_schedule_list.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``data``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``data``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `data` | P1: danh sách rỗng `[]`; P2: có ngày nhưng không có talk nào (`rooms=[]` hoặc thiếu key `talks`/rỗng); P3: có ngày chứa talk có `submission` (có diễn giả); P4: có ngày chứa talk có `submission` không có diễn giả (`display_speaker_names=""`); P5: có ngày chứa talk không có `submission` (break/slot dùng `description`); P6: nhiều talk ở nhiều phòng chưa sắp xếp theo `start` | Không xét kiểu sai ngoài hợp đồng | `len(data)` = 0, 1, 2; số talk trong 1 ngày = 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-128-BB-01 | data: P1 | Không | `draw_schedule_list([])` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-02 | data: P2 | Ngày có 2 phòng: 1 phòng không có key `talks`, 1 phòng `talks=[]` | `draw_schedule_list([{"start": date(2025, 5, 1), "rooms": [{}, {"talks": []}]}])` | `""` (không in tiêu đề ngày) | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-03 | data: P3 | Talk có `submission` (`title="Opening"`, `display_speaker_names="Alice"`, `content_locale="en"`), `room.name="Main"`, `start=09:30` | `draw_schedule_list([{"start": date(2025, 5, 1), "rooms": [{"talks": [talk]}]}])` | `"\n\033[33m2025-05-01\033[0m\n* \033[33m09:30\033[0m Opening, Alice (en); in Main\n"` | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-04 | data: P4 | Talk có `submission` với `display_speaker_names=""` | `draw_schedule_list([{"start": date(2025, 5, 1), "rooms": [{"talks": [talk_no_speaker]}]}])` | Chuỗi chứa `"No speakers"` ở vị trí diễn giả | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-05 | data: P5 | Talk có `submission=None`, `description="Coffee Break"`, `room.name="Lobby"`, `start=11:00` | `draw_schedule_list([{"start": date(2025, 5, 1), "rooms": [{"talks": [break_slot]}]}])` | `"\n\033[33m2025-05-01\033[0m\n* \033[33m11:00\033[0m Coffee Break in Lobby\n"` | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-06 | data: P6 | 2 phòng có talk lúc 14:00 (phòng A) và 10:00 (phòng B) | `draw_schedule_list([{"start": date(2025, 5, 1), "rooms": [{"talks": [talk_14]}, {"talks": [talk_10]}]}])` | Dòng talk 10:00 xuất hiện trước dòng talk 14:00 | Đúng như kết quả mong đợi | Pass |
