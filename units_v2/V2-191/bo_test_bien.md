# V2-191 · `TalkSlot.id_suffix` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 220–230)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_191_TalkSlot_id_suffix.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.event.get_feature_flag("present_multiple_times")``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`)` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(all_slots)`: `0` (`1-1`, bất thường), `1` (biên trả về `""`), `2` (`1+1`, trả về `"-0"` / `"-1"`) | Xét biên mạnh (OFAT) |
| ``self.event.get_feature_flag("present_multiple_times")`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-191-BB-06 | Cận biên | `len(all_slots) == 0` (`1 - 1`, P3) | Cờ `present_multiple_times` bật; `all_slots = []` | `TalkSlot.id_suffix.func(slot)` | Ném `ValueError` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-07 | Biên | `len(all_slots) == 1` (ngưỡng `== 1`, P1) | Cờ `present_multiple_times` bật; `all_slots = [slot]` | `TalkSlot.id_suffix.func(slot)` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-08 | Cận biên | `len(all_slots) == 2` (`1 + 1`, P2, vị trí đầu) | Cờ `present_multiple_times` bật; `all_slots = [slot, other]` | `TalkSlot.id_suffix.func(slot)` | `"-0"` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-09 | Cận biên | `len(all_slots) == 2` (`1 + 1`, P2, vị trí cuối) | Cờ `present_multiple_times` bật; `all_slots = [other, slot]` | `TalkSlot.id_suffix.func(slot)` | `"-1"` | Đúng như kết quả mong đợi | Pass |
