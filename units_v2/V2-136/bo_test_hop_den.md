# Kiểm thử Hộp đen hợp nhất — V2-136 (`ScheduleViewSet.get_queryset`)

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_136_ScheduleViewSet_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: None; P2: có event với current_schedule khác None; P3: có event với current_schedule là None | Không áp dụng |
| Self.request.user.has_perm('schedule.orga_view_schedule', self.event) | P1: True (quyền organiser); P2: False (người dùng thường) | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-136-BB-01` | Phân hoạch | self.event: P1 (None) | self.event = None, self.queryset = default_qs | ScheduleViewSet.get_queryset(view) | Trả về default_qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-136-BB-02` | Phân hoạch | self.event: P2; has_perm: P1 (True) | event.current_schedule.pk = 5, has_perm = True | ScheduleViewSet.get_queryset(view) | Trả về event.schedules.all() | Đúng như kết quả mong đợi | **Pass** |
| `V2-136-BB-03` | Phân hoạch | self.event: P2; has_perm: P2 (False) | event.current_schedule.pk = 5, has_perm = False | ScheduleViewSet.get_queryset(view) | Trả về event.schedules.filter(pk=5) | Đúng như kết quả mong đợi | **Pass** |
| `V2-136-BB-04` | Phân hoạch | self.event: P3 (current_schedule=None); has_perm: P2 (False) | event.current_schedule = None, has_perm = False | ScheduleViewSet.get_queryset(view) | Trả về event.schedules.filter(pk=None) | Đúng như kết quả mong đợi | **Pass** |
