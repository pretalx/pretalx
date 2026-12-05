# Bộ kiểm thử Hộp đen hợp nhất — V2-136 (`ScheduleViewSet.get_queryset`)

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_136_ScheduleViewSet_get_queryset.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`, `self.request.user.has_perm('schedule.orga_view_schedule', self.event)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None; P2: có event với current_schedule khác None; P3: có event với current_schedule là None | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.request.user.has_perm('schedule.orga_view_schedule', self.event)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (quyền organiser); P2: False (người dùng thường) | Không áp dụng | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-136-BB-01` | Phân hoạch | self.event: P1 (None) | self.event = None, self.queryset = default_qs | ScheduleViewSet.get_queryset(view) | Trả về default_qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-136-BB-02` | Phân hoạch | self.event: P2; has_perm: P1 (True) | event.current_schedule.pk = 5, has_perm = True | ScheduleViewSet.get_queryset(view) | Trả về event.schedules.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-136-BB-03` | Phân hoạch | self.event: P2; has_perm: P2 (False) | event.current_schedule.pk = 5, has_perm = False | ScheduleViewSet.get_queryset(view) | Trả về event.schedules.filter(pk=5) | Đúng như kết quả mong đợi | **Pass** |
| `V2-136-BB-04` | Phân hoạch | self.event: P3 (current_schedule=None); has_perm: P2 (False) | event.current_schedule = None, has_perm = False | ScheduleViewSet.get_queryset(view) | Trả về event.schedules.filter(pk=None) | Đúng như kết quả mong đợi | **Pass** |
