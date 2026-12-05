# V2-191 · `TalkSlot.id_suffix` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 220–230)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_191_TalkSlot_id_suffix.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`)`, ``self.event.get_feature_flag("present_multiple_times")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.event.get_feature_flag("present_multiple_times")` | P1: `False` → trả về `""`; P2: `True` → truy vấn `all_slots` | không có | không có biên (`bool`) |
| `all_slots` (danh sách `TalkSlot` cùng `(submission_id, schedule_id)` sắp theo `start`) | P1: `len == 1` (chứa `self`) → `""`; P2: `len >= 2` (chứa `self` ở vị trí `i`) → `f"-{i}"` | P3: `len == 0` hoặc không chứa `self` → `ValueError` | `len(all_slots)`: `0` (`1-1`, bất thường), `1` (biên trả về `""`), `2` (`1+1`, trả về `"-0"` / `"-1"`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-191-BB-01 | `present_multiple_times`: P1 | `event.get_feature_flag("present_multiple_times") == False` | `TalkSlot.id_suffix.func(slot)` | `""` và không truy vấn `TalkSlot.objects.filter` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-02 | `present_multiple_times`: P2; `all_slots`: P1 | Cờ `True`; `all_slots = [slot]` | `TalkSlot.id_suffix.func(slot)` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-03 | `present_multiple_times`: P2; `all_slots`: P2 (`self` ở vị trí 0) | Cờ `True`; `all_slots = [slot, other1, other2]` | `TalkSlot.id_suffix.func(slot)` | `"-0"` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-04 | `present_multiple_times`: P2; `all_slots`: P2 (`self` ở vị trí 2) | Cờ `True`; `all_slots = [other1, other2, slot]` | `TalkSlot.id_suffix.func(slot)` | `"-2"` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-05 | `present_multiple_times`: P2; `all_slots`: P3 | Cờ `True`; `all_slots = []` | `TalkSlot.id_suffix.func(slot)` | Ném `ValueError` | Đúng như kết quả mong đợi | Pass |
