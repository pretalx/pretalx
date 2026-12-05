# V2-205 · `ScheduleNoJsView.get_schedule_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 279–292)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_205_ScheduleNoJsView_get_schedule_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``ScheduleData(...).data``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``schedule.version` (từ `self.get_object()`)`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``ScheduleData(...).data`` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số ngày `len(data)`: 0, 1, 2 | Xét biên mạnh (OFAT) |
| ``schedule.version` (từ `self.get_object()`)` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-205-BB-04 | Biên | `len(data) = 0` (min, 0 ngày) | `ScheduleData.data = []` | `ScheduleNoJsView.get_schedule_data(view)` | `{"data": []}` | Đúng như kết quả mong đợi | Pass |
| V2-205-BB-05 | Cận biên | `len(data) = 1` (min+1, 1 ngày) | `ScheduleData.data` có 1 ngày, 1 phòng rỗng | `ScheduleNoJsView.get_schedule_data(view)` | `{"data": [{"index": 1, "talks": []}]}` | Đúng như kết quả mong đợi | Pass |
| V2-205-BB-06 | Cận biên | `len(data) = 2` (lặp nhiều lần, 2 ngày) | `ScheduleData.data` có 2 ngày, mỗi ngày có talk | `ScheduleNoJsView.get_schedule_data(view)` | Cả 2 ngày đều bỏ `"rooms"` và có `"talks"` đã sắp xếp | Đúng như kết quả mong đợi | Pass |
