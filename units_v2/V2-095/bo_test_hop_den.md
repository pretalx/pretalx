# Kiểm thử Hộp đen hợp nhất — V2-095 (`submissions_for_reviewer`)

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_095_submissions_for_reviewer.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.is_anonymous | P1: False (đã đăng nhập); P2: True (ẩn danh → trả về none()) | — |
| User.get_permissions_for_event(event) | P1: chứa "is_reviewer"; P2: không chứa "is_reviewer" → trả về none() | — |
| Event.active_review_phase | P1: None (dùng event.submissions.none()); P2: proposal_visibility == "assigned" → lọc is_assigned__gte=1; P3: proposal_visibility == "all" (khác "assigned") | — |
| User.get_reviewer_tracks(event) | P1: None (không lọc track); P2: danh sách track (lọc track__in=reviewer_tracks) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-095-BB-01` | Phân hoạch | is_anonymous: P2 (True) | user.is_anonymous=True | submissions_for_reviewer(qs, event, user) | Trả về event.submissions.none(), không gọi queryset.exclude | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-02` | Phân hoạch | is_anonymous: P1; permissions: P2 (không có "is_reviewer") | perms={"is_orga"} | submissions_for_reviewer(qs, event, user) | Trả về event.submissions.none(), không gọi queryset.exclude | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-03` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P1 (None); reviewer_tracks: P1 (None) | active_review_phase=None, reviewer_tracks=None | submissions_for_reviewer(qs, event, user) | Chuyển sang event.submissions.none(), gọi exclude(speakers__user=user) và annotate_assigned_reviews, không gọi filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-04` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P2 ("assigned") | phase.proposal_visibility="assigned" | submissions_for_reviewer(qs, event, user) | Gọi exclude(speakers__user=user), annotate_assigned_reviews, rồi filter(is_assigned__gte=1); không gọi get_reviewer_tracks | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-05` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P3 ("all"); reviewer_tracks: P2 ([t1]) | phase.proposal_visibility="all", reviewer_tracks=[t1] | submissions_for_reviewer(qs, event, user) | Gọi exclude(speakers__user=user), annotate_assigned_reviews, rồi filter(track__in=[t1]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-06` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P3 ("all"); reviewer_tracks: P1 (None) | phase.proposal_visibility="all", reviewer_tracks=None | submissions_for_reviewer(qs, event, user) | Gọi exclude(speakers__user=user), annotate_assigned_reviews, trả về queryset không gọi filter | Đúng như kết quả mong đợi | **Pass** |
