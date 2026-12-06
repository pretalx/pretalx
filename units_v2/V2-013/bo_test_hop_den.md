# Kiểm thử Hộp đen hợp nhất — V2-013 (`TalkSlotViewSet.get_queryset`)

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_013_TalkSlotViewSet_get_queryset.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.event | P1: có event | P2: None (sinh tài liệu) |
| Self.is_orga | P1: True (mọi slot của event); P2: False (public_talk_slots) | — |
| Self.action | P1: 'list'; P2: khác ('retrieve') | — |
| Expand | P1: rỗng; P2: 'submission' hoặc 'submission.*' (sau strip); P3: submission.track/submission.submission_type; P4: 'submissions' (không khớp) | — |
| Query param filter (submission/schedule/schedule_version/speaker/room...) | P1: không có filter; P2: có ít nhất 1 | — |
| Event.current_schedule | P1: có; P2: None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-013-BB-01` | Phân hoạch | event: P1; orga: P1; action: P1; expand: P1; filter: P1; current: P1 | Event có schedule v1 (slot A) và WIP (slot A', B); user orga | GET /slots/ | Chỉ slot của current_schedule v1; Prefetch submission với .only('code','duration','submission_type','event') | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-02` | Phân hoạch | orga: P2; action: P1; expand: P2; filter: P1; current: P1 | Như trên; v1 có thêm slot ẩn (is_visible=False); lịch public | GET /slots/?expand= submission (anonymous) | Chỉ slot public của v1, không có slot ẩn; submission_expanded=True (strip) → prefetch submission select_related event/submission_type/track, prefetch speakers, submission__tags, submission__resources | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-03` | Phân hoạch | orga: P1; action: P1; expand: P4; filter: P1; current: P2 | Event chưa release (current_schedule=None); user orga | GET /slots/?expand=submissions | submission_expanded=False (không khớp 'submission'/'submission.'); kết quả rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-04` | Phân hoạch | orga: P1; action: P1; expand: P3; filter: P2 | Event có v1 và WIP; user orga | GET /slots/?schedule=<wip.pk>&expand=submission.track | Không lọc theo current_schedule; slot WIP được trả về theo filterset; prefetch_related 'submission__track' | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-05` | Phân hoạch | orga: P1; action: P2; expand: P3 | Slot thuộc schedule cũ v0; user orga | GET /slots/<id>/?expand=submission.submission_type | select_related submission,... và 'submission__submission_type'; không lọc current_schedule → tìm thấy slot v0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-013-BB-06` | Phân hoạch | event: P2 | Sinh tài liệu API | get_queryset với event=None | Trả về self.queryset (class-level) không đổi | Đúng như kết quả mong đợi | **Pass** |
