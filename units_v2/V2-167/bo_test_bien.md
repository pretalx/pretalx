# V2-167 · `apply_timezone_edit` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/event.py` (dòng 408–421)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_167_apply_timezone_edit.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``event.wip_schedule.talks` (số slot có `start != None`)`, `chênh lệch múi giờ (`old_event.tz` so với `event.tz`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``event.wip_schedule.talks` (số slot có `start != None`)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0 slot (Biên), 1 slot (Cận biên) | Xét biên mạnh (OFAT) |
| `chênh lệch múi giờ (`old_event.tz` so với `event.tz`)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | chênh lệch offset (độ phân giải phút theo `_make_naive`): `0 phút` (Biên), `+1 phút` và `-1 phút` (Cận biên) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-167-BB-05 | Biên | talks: 0 slot (`start != None`) | `wip_schedule.talks` rỗng | `event(tz=UTC+00:00)`, `old_event(tz=UTC+00:01)` | Không gọi `_move_slots`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-167-BB-06 | Cận biên | talks: 1 slot (`start != None`); offset: `+1 phút` | `first_slot.start = 2026-06-10 10:00:00+00:00` | `event(tz=UTC)`, `old_event(tz=UTC+00:01)` | Gọi `_move_slots(event, timedelta(minutes=1), past=True)` | Đúng như kết quả mong đợi | Pass |
| V2-167-BB-07 | Biên | offset: `0 phút` (`delta == 0`) | `first_slot.start = 2026-06-10 10:00:00+00:00` | `event(tz=UTC)`, `old_event(tz=UTC)` | Không gọi `_move_slots`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-167-BB-08 | Cận biên | offset: `-1 phút` (`delta == -1m`) | `first_slot.start = 2026-06-10 10:00:00+00:00` | `event(tz=UTC+00:01)`, `old_event(tz=UTC)` | Gọi `_move_slots(event, timedelta(minutes=-1), past=True)` | Đúng như kết quả mong đợi | Pass |
