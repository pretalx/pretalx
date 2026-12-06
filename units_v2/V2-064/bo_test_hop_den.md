# Kiểm thử Hộp đen hợp nhất — V2-064 (`SubmissionTable.__init__`)

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_064_SubmissionTable___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm chỉ có các biến Bật/Tắt hoặc trạng thái rời rạc, không có biến mang biên số.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào**. Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Quyền xem diễn giả (can_view_speakers) | P1: None (lấy từ quyền sự kiện); P2: True; P3: False | — |
| Quyền cập nhật bài nộp (has_update_permission) | P1: True; P2: False | — |
| Sự kiện hiện tại (self.event) | P1: có đối tượng sự kiện; P2: None (không có sự kiện) | — |
| Cờ tính năng đăng ký tham dự (attendee_signup) | P1: True (bật); P2: False (tắt) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-064-BB-01` | Phân hoạch | can_view_speakers: P2; has_update_permission: P1; self.event: P1; attendee_signup: P1 | exclude=[] | can_view_speakers=True | self.can_view_speakers=True; self.exclude=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-02` | Phân hoạch | can_view_speakers: P3; has_update_permission: P1; self.event: P1; attendee_signup: P1 | exclude=[] | can_view_speakers=False | self.can_view_speakers=False; self.exclude=['speakers', 'speaker_ids', 'speaker_emails'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-03` | Phân hoạch | can_view_speakers: P2; has_update_permission: P2; self.event: P1; attendee_signup: P1 | exclude=[] | can_view_speakers=True | self.exclude=['is_featured', 'actions', 'internal_notes', 'speaker_emails'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-04` | Phân hoạch | can_view_speakers: P1 (perm=True); has_update_permission: P1; self.event: P1; attendee_signup: P2 | has_event_permission→True, exclude=['base'] | can_view_speakers=None | self.can_view_speakers=True; self.exclude=['base', 'requires_signup', 'attendee_signup_count'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-064-BB-05` | Phân hoạch | can_view_speakers: P1 (perm=False); has_update_permission: P2; self.event: P2 (None) | has_event_permission→False, exclude=[] | can_view_speakers=None | self.can_view_speakers=False; self.exclude chứa đủ 8 cột bị loại trừ | Đúng như kết quả mong đợi | **Pass** |
