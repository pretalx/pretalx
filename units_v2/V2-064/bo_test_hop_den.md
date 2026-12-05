# Kiểm thử Hộp đen hợp nhất — V2-064 (`SubmissionTable.__init__`)

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_064_SubmissionTable___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Can_view_speakers | P1: None (lấy từ has_event_permission); P2: True; P3: False | — |
| Self.has_update_permission | P1: True; P2: False | — |
| Self.event & attendee_signup flag | P1: event != None và attendee_signup=True; P2: event != None và attendee_signup=False; P3: event=None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-064-BB-01` | Phân hoạch | can_view_speakers: P2 (True); has_update_permission: P1 (True); event: P1 (flag=True) | exclude=[] | can_view_speakers=True | self.can_view_speakers=True; self.exclude=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-02` | Phân hoạch | can_view_speakers: P3 (False); has_update_permission: P1 (True); event: P1 (flag=True) | exclude=[] | can_view_speakers=False | self.can_view_speakers=False; self.exclude=['speakers', 'speaker_ids', 'speaker_emails'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-03` | Phân hoạch | can_view_speakers: P2 (True); has_update_permission: P2 (False); event: P1 (flag=True) | exclude=[] | can_view_speakers=True | self.exclude=['is_featured', 'actions', 'internal_notes', 'speaker_emails'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-04` | Phân hoạch | can_view_speakers: P1 (None → perm=True); has_update_permission: P1 (True); event: P2 (flag=False) | has_event_permission→True, exclude=['base'] | can_view_speakers=None | self.can_view_speakers=True; self.exclude=['base', 'requires_signup', 'attendee_signup_count'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-05` | Phân hoạch | can_view_speakers: P1 (None → perm=False); has_update_permission: P2 (False); event: P3 (None) | has_event_permission→False, exclude=[] | can_view_speakers=None | self.can_view_speakers=False; self.exclude chứa đủ 8 cột bị loại trừ | Đúng như kết quả mong đợi | **Pass** |
