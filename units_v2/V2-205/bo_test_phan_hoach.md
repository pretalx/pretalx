# V2-205 · `ScheduleNoJsView.get_schedule_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 279–292)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_205_ScheduleNoJsView_get_schedule_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``ScheduleData(...).data``, ``schedule.version` (từ `self.get_object()`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``ScheduleData(...).data``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `schedule.version` (từ `self.get_object()`) | P1: truthy (vd `"1.0"`) → `with_accepted=False`; P2: falsy (`None`/`""`) → `with_accepted=True` | không có | không có biên số |
| `ScheduleData(...).data` | P1: danh sách ngày rỗng `[]` → `{"data": []}`; P2: ≥ 1 ngày có `"rooms"` (phòng có/không có `"talks"`) → gom & sắp xếp talks theo `talk_sort_key` | P3: ngày thiếu khóa `"rooms"` → `KeyError` | số ngày `len(data)`: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-205-BB-01 | version: P1; data: P1 | `schedule.version = "1.0"`, `ScheduleData.data = []` | `ScheduleNoJsView.get_schedule_data(view)` | `{"data": []}`, gọi `ScheduleData(..., with_accepted=False, with_breaks=True, with_tags=True)` | Đúng như kết quả mong đợi | Pass |
| V2-205-BB-02 | version: P2; data: P2 | `schedule.version = None`, `data` có 1 ngày với 2 phòng (có talk cần sắp xếp và 1 phòng không có key `"talks"`) | `ScheduleNoJsView.get_schedule_data(view)` | Xóa `"rooms"`, gán `"talks"` đã sắp xếp theo `(start, position/id)`, gọi `ScheduleData` với `with_accepted=True` | Đúng như kết quả mong đợi | Pass |
| V2-205-BB-03 | version: P1; data: P3 (Invalid) | `data` có 1 ngày thiếu key `"rooms"` | `ScheduleNoJsView.get_schedule_data(view)` | Ném `KeyError` | Đúng như kết quả mong đợi | Pass |
