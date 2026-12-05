# V2-064 · `SubmissionTable.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 349–366)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_064_SubmissionTable___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `can_view_speakers`, `self.has_update_permission`, `self.event & attendee_signup flag`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| can_view_speakers | P1: None (lấy từ has_event_permission); P2: True; P3: False | - | không có biên số – chỉ phân hoạch (bool/None) |
| self.has_update_permission | P1: True; P2: False | - | không có biên số – chỉ phân hoạch (bool) |
| self.event & attendee_signup flag | P1: event != None và attendee_signup=True; P2: event != None và attendee_signup=False; P3: event=None | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-064-BB-01 | can_view_speakers: P2 (True); has_update_permission: P1 (True); event: P1 (flag=True) | exclude=[] | can_view_speakers=True | self.can_view_speakers=True; self.exclude=[] | Đúng như kết quả mong đợi | Pass |
| V2-064-BB-02 | can_view_speakers: P3 (False); has_update_permission: P1 (True); event: P1 (flag=True) | exclude=[] | can_view_speakers=False | self.can_view_speakers=False; self.exclude=['speakers', 'speaker_ids', 'speaker_emails'] | Đúng như kết quả mong đợi | Pass |
| V2-064-BB-03 | can_view_speakers: P2 (True); has_update_permission: P2 (False); event: P1 (flag=True) | exclude=[] | can_view_speakers=True | self.exclude=['is_featured', 'actions', 'internal_notes', 'speaker_emails'] | Đúng như kết quả mong đợi | Pass |
| V2-064-BB-04 | can_view_speakers: P1 (None → perm=True); has_update_permission: P1 (True); event: P2 (flag=False) | has_event_permission→True, exclude=['base'] | can_view_speakers=None | self.can_view_speakers=True; self.exclude=['base', 'requires_signup', 'attendee_signup_count'] | Đúng như kết quả mong đợi | Pass |
| V2-064-BB-05 | can_view_speakers: P1 (None → perm=False); has_update_permission: P2 (False); event: P3 (None) | has_event_permission→False, exclude=[] | can_view_speakers=None | self.can_view_speakers=False; self.exclude chứa đủ 8 cột bị loại trừ | Đúng như kết quả mong đợi | Pass |
