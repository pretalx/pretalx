# Bộ kiểm thử Hộp đen hợp nhất — V2-167 (`apply_timezone_edit`)

- **File nguồn:** `src/pretalx/event/domain/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_167_apply_timezone_edit.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `event.wip_schedule.talks (số slot có start != None)` — Kiểu/bước: `datetime (ε = 1 giây)`, `nom`: `mốc thời gian giữa khoảng hợp lệ`, Biên & cận biên: 0 slot (Biên), 1 slot (Cận biên).
  - `chênh lệch múi giờ (old_event.tz so với event.tz)` — Kiểu/bước: `date (ε = 1 ngày)`, `nom`: `mốc ngày giữa miền hợp lệ`, Biên & cận biên: chênh lệch offset (độ phân giải phút theo _make_naive): 0 phút (Biên), +1 phút và -1 phút (Cận biên).
  - ``event.wip_schedule.talks` (số slot có `start != None`)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0 slot (Biên), 1 slot (Cận biên).
  - `chênh lệch múi giờ (`old_event.tz` so với `event.tz`)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: chênh lệch offset (độ phân giải phút theo `_make_naive`): `0 phút` (Biên), `+1 phút` và `-1 phút` (Cận biên).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event.wip_schedule.talks (số slot có start != None)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: 0 slot (first() là None) → thoát sớm, không gọi _move_slots; P2: ≥1 slot → tính chênh lệch múi giờ | không có | 0 slot (Biên), 1 slot (Cận biên) |
| `chênh lệch múi giờ (old_event.tz so với event.tz)` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: cùng offset (delta == 0) → không gọi _move_slots; P2: old_event.tz lớn hơn event.tz (delta > 0) → gọi _move_slots(event, delta, past=True); P3: old_event.tz nhỏ hơn event.tz (delta < 0) → gọi _move_slots(event, delta, past=True) | không có | chênh lệch offset (độ phân giải phút theo _make_naive): 0 phút (Biên), +1 phút và -1 phút (Cận biên) |
| ``event.wip_schedule.talks` (số slot có `start != None`)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | 0 slot (Biên), 1 slot (Cận biên) |
| `chênh lệch múi giờ (`old_event.tz` so với `event.tz`)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | chênh lệch offset (độ phân giải phút theo `_make_naive`): `0 phút` (Biên), `+1 phút` và `-1 phút` (Cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-167-BB-01` | Phân hoạch | talks: P1 | Không có talk slot nào có start != None | event(tz=UTC+2), old_event(tz=UTC) | Không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-02` | Phân hoạch | talks: P2; chênh lệch tz: P1 | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC+2), old_event(tz=UTC+2) | delta == 0, không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-03` | Phân hoạch | talks: P2; chênh lệch tz: P2 | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC), old_event(tz=UTC+2) | Gọi _move_slots(event, timedelta(hours=2), past=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-04` | Phân hoạch | talks: P2; chênh lệch tz: P3 | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC+3), old_event(tz=UTC+1) | Gọi _move_slots(event, timedelta(hours=-2), past=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-05` | Biên | talks: 0 slot (start != None) | wip_schedule.talks rỗng | event(tz=UTC+00:00), old_event(tz=UTC+00:01) | Không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-06` | Cận biên | talks: 1 slot (start != None); offset: +1 phút | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC), old_event(tz=UTC+00:01) | Gọi _move_slots(event, timedelta(minutes=1), past=True) | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-07` | Biên | offset: 0 phút (delta == 0) | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC), old_event(tz=UTC) | Không gọi _move_slots, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-167-BB-08` | Cận biên | offset: -1 phút (delta == -1m) | first_slot.start = 2026-06-10 10:00:00+00:00 | event(tz=UTC+00:01), old_event(tz=UTC) | Gọi _move_slots(event, timedelta(minutes=-1), past=True) | Đúng như kết quả mong đợi | **Pass** |
