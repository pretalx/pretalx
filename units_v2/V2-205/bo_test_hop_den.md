# Bộ kiểm thử Hộp đen hợp nhất — V2-205 (`ScheduleNoJsView.get_schedule_data`)

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_205_ScheduleNoJsView_get_schedule_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `ScheduleData(...).data` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số ngày `len(data)`: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `schedule.version`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `schedule.version` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: truthy (vd '1.0') → with_accepted=False; P2: falsy (None/'') → with_accepted=True | không có | Không có biên số – chỉ phân hoạch |
| `ScheduleData(...).data` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: danh sách rỗng [] → {'data': []}; P2: ≥ 1 ngày có 'rooms' → gom & sắp xếp talks | P3: ngày thiếu khóa 'rooms' → KeyError | số ngày `len(data)`: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-205-BB-01` | Phân hoạch | version: P1; data: P1 | schedule.version = '1.0', data = [] | ScheduleNoJsView.get_schedule_data(view) | {'data': []}, with_accepted=False | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-02` | Phân hoạch | version: P2; data: P2 | schedule.version = None, 1 ngày có 2 phòng | ScheduleNoJsView.get_schedule_data(view) | Xóa 'rooms', 'talks' được sắp xếp đúng, with_accepted=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-03` | Phân hoạch | version: P1; data: P3 (Invalid) | 1 ngày thiếu khóa 'rooms' | ScheduleNoJsView.get_schedule_data(view) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-04` | Biên | len(data) = 0 (min) | ScheduleData.data = [] | ScheduleNoJsView.get_schedule_data(view) | {'data': []} | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-05` | Cận biên | len(data) = 1 (min+1) | ScheduleData.data có 1 ngày 1 phòng rỗng | ScheduleNoJsView.get_schedule_data(view) | {'data': [{'index': 1, 'talks': []}]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-205-BB-06` | Cận biên | len(data) = 2 (lặp nhiều lần) | ScheduleData.data có 2 ngày | ScheduleNoJsView.get_schedule_data(view) | Cả 2 ngày đều bỏ 'rooms' và có 'talks' đã sắp xếp | Đúng như kết quả mong đợi | **Pass** |
