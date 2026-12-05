# V2-027 · `compute_signup_warnings` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 353–449)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_027_compute_signup_warnings.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``no_capacity_slots``, ``scheduled_slots` (`room_capacity`, `explicit_capacity`, `signup_count`)`, ``schedule.previous_schedule``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``no_capacity_slots`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử: `0`, `1` | Xét biên mạnh (OFAT) |
| ``scheduled_slots` (`room_capacity`, `explicit_capacity`, `signup_count`)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `room_capacity` vs `current_capacity`: `==`, `+1`, `-1`; `signup_count` vs `room_capacity`: `==`, `+1`, `-1` | Xét biên mạnh (OFAT) |
| ``schedule.previous_schedule`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số submission bị loại có attendee: `0`, `1` | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-027-BB-07 | Cận biên | `room_capacity = current_capacity - 1` (`29 < 30`) | `room_capacity=29, explicit_capacity=30, signup_count=0` | `compute_signup_warnings(schedule)` | `signup_room_too_large == []` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-08 | Biên | `room_capacity = current_capacity` (`30 == 30`) | `room_capacity=30, explicit_capacity=30, signup_count=0` | `compute_signup_warnings(schedule)` | `signup_room_too_large == []` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-09 | Cận biên | `room_capacity = current_capacity + 1` (`31 > 30`) | `room_capacity=31, explicit_capacity=30, signup_count=0` | `compute_signup_warnings(schedule)` | `len(signup_room_too_large) == 1` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-10 | Cận biên | `signup_count = room_capacity - 1` (`29 < 30`) | `room_capacity=30, explicit_capacity=None, signup_count=29` | `compute_signup_warnings(schedule)` | `signup_overfull == []` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-11 | Biên | `signup_count = room_capacity` (`30 == 30`) | `room_capacity=30, explicit_capacity=None, signup_count=30` | `compute_signup_warnings(schedule)` | `signup_overfull == []` | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-12 | Cận biên | `signup_count = room_capacity + 1` (`31 > 30`) | `room_capacity=30, explicit_capacity=None, signup_count=31` | `compute_signup_warnings(schedule)` | `len(signup_overfull) == 1` | Đúng như kết quả mong đợi | Pass |
