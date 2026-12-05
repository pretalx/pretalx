# U050 · `TalkSlotViewSet.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 312–379)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U050_TalkSlotViewSet_get_queryset.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.event`, `self.is_orga`, `self.action`, `Input [self] → expand`, `query param filter (submission/schedule/schedule_version/speaker/room...)`, `event.current_schedule`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.event | P1: có event | P2: None (sinh tài liệu) | không có biên số – chỉ phân hoạch |
| self.is_orga | P1: True (mọi slot của event); P2: False (public_talk_slots) |  | không có biên số – chỉ phân hoạch |
| self.action | P1: 'list'; P2: khác ('retrieve') |  | không có biên số – chỉ phân hoạch |
| Input [self] → expand | P1: rỗng; P2: 'submission' hoặc 'submission.*' (sau strip); P3: submission.track/submission.submission_type; P4: 'submissions' (không khớp) |  | không có biên số – chỉ phân hoạch |
| query param filter (submission/schedule/schedule_version/speaker/room...) | P1: không có filter; P2: có ít nhất 1 |  | không có biên số – chỉ phân hoạch |
| event.current_schedule | P1: có; P2: None |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U050-BB-01 | event: P1; orga: P1; action: P1; expand: P1; filter: P1; current: P1 | Event có schedule v1 (slot A) và WIP (slot A', B); user orga | GET /slots/ | Chỉ slot của current_schedule v1; Prefetch submission với .only('code','duration','submission_type','event') | Đúng như kết quả mong đợi | Pass |
| U050-BB-02 | orga: P2; action: P1; expand: P2; filter: P1; current: P1 | Như trên; v1 có thêm slot ẩn (is_visible=False); lịch public | GET /slots/?expand= submission (anonymous) | Chỉ slot public của v1, không có slot ẩn; submission_expanded=True (strip) → prefetch submission select_related event/submission_type/track, prefetch speakers, submission__tags, submission__resources | Đúng như kết quả mong đợi | Pass |
| U050-BB-03 | orga: P1; action: P1; expand: P4; filter: P1; current: P2 | Event chưa release (current_schedule=None); user orga | GET /slots/?expand=submissions | submission_expanded=False (không khớp 'submission'/'submission.'); kết quả rỗng | Đúng như kết quả mong đợi | Pass |
| U050-BB-04 | orga: P1; action: P1; expand: P3; filter: P2 | Event có v1 và WIP; user orga | GET /slots/?schedule=<wip.pk>&expand=submission.track | Không lọc theo current_schedule; slot WIP được trả về theo filterset; prefetch_related 'submission__track' | Đúng như kết quả mong đợi | Pass |
| U050-BB-05 | orga: P1; action: P2; expand: P3 | Slot thuộc schedule cũ v0; user orga | GET /slots/<id>/?expand=submission.submission_type | select_related submission,... và 'submission__submission_type'; không lọc current_schedule → tìm thấy slot v0 | Đúng như kết quả mong đợi | Pass |
| U050-BB-06 | event: P2 | Sinh tài liệu API | get_queryset với event=None | Trả về self.queryset (class-level) không đổi | Đúng như kết quả mong đợi | Pass |
