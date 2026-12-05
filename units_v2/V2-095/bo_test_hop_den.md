# Bộ kiểm thử Hộp đen hợp nhất — V2-095 (`submissions_for_reviewer`)

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_095_submissions_for_reviewer.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user.is_anonymous`, `user.get_permissions_for_event(event)`, `event.active_review_phase`, `user.get_reviewer_tracks(event)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user.is_anonymous` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False (đã đăng nhập); P2: True (ẩn danh → trả về none()) | — | không có biên số – bool |
| `user.get_permissions_for_event(event)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chứa "is_reviewer"; P2: không chứa "is_reviewer" → trả về none() | — | không có biên số – chỉ phân hoạch |
| `event.active_review_phase` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (dùng event.submissions.none()); P2: proposal_visibility == "assigned" → lọc is_assigned__gte=1; P3: proposal_visibility == "all" (khác "assigned") | — | không có biên số – chỉ phân hoạch |
| `user.get_reviewer_tracks(event)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (không lọc track); P2: danh sách track (lọc track__in=reviewer_tracks) | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-095-BB-01` | Phân hoạch | is_anonymous: P2 (True) | user.is_anonymous=True | submissions_for_reviewer(qs, event, user) | Trả về event.submissions.none(), không gọi queryset.exclude | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-02` | Phân hoạch | is_anonymous: P1; permissions: P2 (không có "is_reviewer") | perms={"is_orga"} | submissions_for_reviewer(qs, event, user) | Trả về event.submissions.none(), không gọi queryset.exclude | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-03` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P1 (None); reviewer_tracks: P1 (None) | active_review_phase=None, reviewer_tracks=None | submissions_for_reviewer(qs, event, user) | Chuyển sang event.submissions.none(), gọi exclude(speakers__user=user) và annotate_assigned_reviews, không gọi filter | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-04` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P2 ("assigned") | phase.proposal_visibility="assigned" | submissions_for_reviewer(qs, event, user) | Gọi exclude(speakers__user=user), annotate_assigned_reviews, rồi filter(is_assigned__gte=1); không gọi get_reviewer_tracks | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-05` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P3 ("all"); reviewer_tracks: P2 ([t1]) | phase.proposal_visibility="all", reviewer_tracks=[t1] | submissions_for_reviewer(qs, event, user) | Gọi exclude(speakers__user=user), annotate_assigned_reviews, rồi filter(track__in=[t1]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-095-BB-06` | Phân hoạch | is_anonymous: P1; permissions: P1; active_review_phase: P3 ("all"); reviewer_tracks: P1 (None) | phase.proposal_visibility="all", reviewer_tracks=None | submissions_for_reviewer(qs, event, user) | Gọi exclude(speakers__user=user), annotate_assigned_reviews, trả về queryset không gọi filter | Đúng như kết quả mong đợi | **Pass** |
