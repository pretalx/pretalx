# Bộ kiểm thử Hộp đen hợp nhất — V2-064 (`SubmissionTable.__init__`)

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_064_SubmissionTable___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `can_view_speakers`, `self.has_update_permission`, `self.event & attendee_signup flag`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `can_view_speakers` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (lấy từ has_event_permission); P2: True; P3: False | - | không có biên số – chỉ phân hoạch (bool/None) |
| `self.has_update_permission` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: True; P2: False | - | không có biên số – chỉ phân hoạch (bool) |
| `self.event & attendee_signup flag` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: event != None và attendee_signup=True; P2: event != None và attendee_signup=False; P3: event=None | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-064-BB-01` | Phân hoạch | can_view_speakers: P2 (True); has_update_permission: P1 (True); event: P1 (flag=True) | exclude=[] | can_view_speakers=True | self.can_view_speakers=True; self.exclude=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-02` | Phân hoạch | can_view_speakers: P3 (False); has_update_permission: P1 (True); event: P1 (flag=True) | exclude=[] | can_view_speakers=False | self.can_view_speakers=False; self.exclude=['speakers', 'speaker_ids', 'speaker_emails'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-03` | Phân hoạch | can_view_speakers: P2 (True); has_update_permission: P2 (False); event: P1 (flag=True) | exclude=[] | can_view_speakers=True | self.exclude=['is_featured', 'actions', 'internal_notes', 'speaker_emails'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-04` | Phân hoạch | can_view_speakers: P1 (None → perm=True); has_update_permission: P1 (True); event: P2 (flag=False) | has_event_permission→True, exclude=['base'] | can_view_speakers=None | self.can_view_speakers=True; self.exclude=['base', 'requires_signup', 'attendee_signup_count'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-05` | Phân hoạch | can_view_speakers: P1 (None → perm=False); has_update_permission: P2 (False); event: P3 (None) | has_event_permission→False, exclude=[] | can_view_speakers=None | self.can_view_speakers=False; self.exclude chứa đủ 8 cột bị loại trừ | Đúng như kết quả mong đợi | **Pass** |
