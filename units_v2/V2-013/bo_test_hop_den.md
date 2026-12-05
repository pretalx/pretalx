# Bộ kiểm thử Hộp đen hợp nhất — V2-013 (`TalkSlotViewSet.get_queryset`)

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_013_TalkSlotViewSet_get_queryset.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event`, `self.is_orga`, `self.action`, `Input [self] → expand`, `query param filter (submission/schedule/schedule_version/speaker/room...)`, `event.current_schedule`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có event | P2: None (sinh tài liệu) | không có biên số – chỉ phân hoạch |
| `self.is_orga` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (mọi slot của event); P2: False (public_talk_slots) | - | không có biên số – chỉ phân hoạch |
| `self.action` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'list'; P2: khác ('retrieve') | - | không có biên số – chỉ phân hoạch |
| `Input [self] → expand` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: rỗng; P2: 'submission' hoặc 'submission.*' (sau strip); P3: submission.track/submission.submission_type; P4: 'submissions' (không khớp) | - | không có biên số – chỉ phân hoạch |
| `query param filter (submission/schedule/schedule_version/speaker/room...)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không có filter; P2: có ít nhất 1 | - | không có biên số – chỉ phân hoạch |
| `event.current_schedule` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: None | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U050-BB-01` | Phân hoạch | event: P1; orga: P1; action: P1; expand: P1; filter: P1; current: P1 | Event có schedule v1 (slot A) và WIP (slot A', B); user orga | GET /slots/ | Chỉ slot của current_schedule v1; Prefetch submission với .only('code','duration','submission_type','event') | Đúng như kết quả mong đợi | **Pass** |
| `U050-BB-02` | Phân hoạch | orga: P2; action: P1; expand: P2; filter: P1; current: P1 | Như trên; v1 có thêm slot ẩn (is_visible=False); lịch public | GET /slots/?expand= submission (anonymous) | Chỉ slot public của v1, không có slot ẩn; submission_expanded=True (strip) → prefetch submission select_related event/submission_type/track, prefetch speakers, submission__tags, submission__resources | Đúng như kết quả mong đợi | **Pass** |
| `U050-BB-03` | Phân hoạch | orga: P1; action: P1; expand: P4; filter: P1; current: P2 | Event chưa release (current_schedule=None); user orga | GET /slots/?expand=submissions | submission_expanded=False (không khớp 'submission'/'submission.'); kết quả rỗng | Đúng như kết quả mong đợi | **Pass** |
| `U050-BB-04` | Phân hoạch | orga: P1; action: P1; expand: P3; filter: P2 | Event có v1 và WIP; user orga | GET /slots/?schedule=<wip.pk>&expand=submission.track | Không lọc theo current_schedule; slot WIP được trả về theo filterset; prefetch_related 'submission__track' | Đúng như kết quả mong đợi | **Pass** |
| `U050-BB-05` | Phân hoạch | orga: P1; action: P2; expand: P3 | Slot thuộc schedule cũ v0; user orga | GET /slots/<id>/?expand=submission.submission_type | select_related submission,... và 'submission__submission_type'; không lọc current_schedule → tìm thấy slot v0 | Đúng như kết quả mong đợi | **Pass** |
| `U050-BB-06` | Phân hoạch | event: P2 | Sinh tài liệu API | get_queryset với event=None | Trả về self.queryset (class-level) không đổi | Đúng như kết quả mong đợi | **Pass** |
