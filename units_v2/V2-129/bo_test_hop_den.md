# Bộ kiểm thử Hộp đen hợp nhất — V2-129 (`TalkView.get_context_data`)

- **File nguồn:** `src/pretalx/agenda/views/talk.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_129_TalkView_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.event.current_schedule / wip_schedule`, `self.request.user.has_perm('schedule.view_schedule', schedule)`, `self.scheduling_information_visible`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.event.current_schedule / wip_schedule` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: current_schedule khác None (dùng current_schedule); P2: current_schedule là None (fallback sang wip_schedule) | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.request.user.has_perm('schedule.view_schedule', schedule)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (có quyền xem lịch); P2: False (không có quyền xem lịch → trả về sớm) | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.scheduling_information_visible` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (gọi get_slot_context và gộp vào ctx); P2: False (không gọi get_slot_context) | Không áp dụng | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-129-BB-01` | Phân hoạch | current_schedule: P1; has_perm: P2 | current_schedule tồn tại, has_perm trả về False | view.get_context_data(extra=1) | ctx có speakers và extra=1, không có key talk_slots, không gọi get_slot_context | Đúng như kết quả mong đợi | **Pass** |
| `V2-129-BB-02` | Phân hoạch | current_schedule: P1; has_perm: P1; scheduling_information_visible: P2 | current_schedule tồn tại, has_perm=True, scheduling_information_visible=False | view.get_context_data() | ctx có speakers và talk_slots từ current_schedule, không gọi get_slot_context | Đúng như kết quả mong đợi | **Pass** |
| `V2-129-BB-03` | Phân hoạch | current_schedule: P1; has_perm: P1; scheduling_information_visible: P1 | current_schedule tồn tại, has_perm=True, scheduling_information_visible=True | view.get_context_data() | ctx có speakers, talk_slots và các key trả về từ get_slot_context(list(talk_slots)) | Đúng như kết quả mong đợi | **Pass** |
| `V2-129-BB-04` | Phân hoạch | current_schedule: P2; has_perm: P1; scheduling_information_visible: P1 | current_schedule=None, wip_schedule tồn tại, has_perm=True, scheduling_information_visible=True | view.get_context_data() | Kiểm tra quyền và truy vấn talks trên wip_schedule, gộp kết quả get_slot_context vào ctx | Đúng như kết quả mong đợi | **Pass** |
