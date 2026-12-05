# Kiểm thử Hộp đen hợp nhất — V2-129 (`TalkView.get_context_data`)

- **File nguồn:** `src/pretalx/agenda/views/talk.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_129_TalkView_get_context_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.event.current_schedule / wip_schedule | P1: current_schedule khác None (dùng current_schedule); P2: current_schedule là None (fallback sang wip_schedule) | Không áp dụng |
| Self.request.user.has_perm('schedule.view_schedule', schedule) | P1: True (có quyền xem lịch); P2: False (không có quyền xem lịch → trả về sớm) | Không áp dụng |
| Self.scheduling_information_visible | P1: True (gọi get_slot_context và gộp vào ctx); P2: False (không gọi get_slot_context) | Không áp dụng |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-129-BB-01` | Phân hoạch | current_schedule: P1; has_perm: P2 | current_schedule tồn tại, has_perm trả về False | view.get_context_data(extra=1) | ctx có speakers và extra=1, không có key talk_slots, không gọi get_slot_context | Đúng như kết quả mong đợi | **Pass** |
| `V2-129-BB-02` | Phân hoạch | current_schedule: P1; has_perm: P1; scheduling_information_visible: P2 | current_schedule tồn tại, has_perm=True, scheduling_information_visible=False | view.get_context_data() | ctx có speakers và talk_slots từ current_schedule, không gọi get_slot_context | Đúng như kết quả mong đợi | **Pass** |
| `V2-129-BB-03` | Phân hoạch | current_schedule: P1; has_perm: P1; scheduling_information_visible: P1 | current_schedule tồn tại, has_perm=True, scheduling_information_visible=True | view.get_context_data() | ctx có speakers, talk_slots và các key trả về từ get_slot_context(list(talk_slots)) | Đúng như kết quả mong đợi | **Pass** |
| `V2-129-BB-04` | Phân hoạch | current_schedule: P2; has_perm: P1; scheduling_information_visible: P1 | current_schedule=None, wip_schedule tồn tại, has_perm=True, scheduling_information_visible=True | view.get_context_data() | Kiểm tra quyền và truy vấn talks trên wip_schedule, gộp kết quả get_slot_context vào ctx | Đúng như kết quả mong đợi | **Pass** |
