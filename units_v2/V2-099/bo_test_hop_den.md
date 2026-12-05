# Bộ kiểm thử Hộp đen hợp nhất — V2-099 (`has_reviewer_access`)

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_099_has_reviewer_access.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user`, `obj`, `event.active_review_phase`, `user.get_permissions_for_event(event)`, `user.get_reviewer_tracks(event)`, `obj.assigned_reviewers.all()`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: người dùng đã đăng nhập (is_anonymous=False) | P2: None hoặc is_anonymous=True → False | không có biên số – chỉ phân hoạch |
| `obj` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: trực tiếp có .event hợp lệ; P2: đối tượng bọc có .submission chứa .event hợp lệ | P3: obj.event là None hoặc ném AttributeError/ObjectDoesNotExist → False | không có biên số – chỉ phân hoạch |
| `event.active_review_phase` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: proposal_visibility == "all"; P2: proposal_visibility == "assigned" (khác "all") | P3: None → False | không có biên số – chỉ phân hoạch |
| `user.get_permissions_for_event(event)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chứa "is_reviewer" | P2: không chứa "is_reviewer" → False | không có biên số – chỉ phân hoạch |
| `user.get_reviewer_tracks(event)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (tất cả track → True); P2: tập chứa obj.track_id → True; P3: tập không chứa obj.track_id → False | — | không có biên số – chỉ phân hoạch |
| `obj.assigned_reviewers.all()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chứa user → True; P2: không chứa user → False | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-099-BB-01` | Phân hoạch | user: P2 (None và is_anonymous=True) | obj hợp lệ | has_reviewer_access(None, obj) và has_reviewer_access(anon_user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-02` | Phân hoạch | user: P1; obj: P3 (event ném ObjectDoesNotExist / None) | obj ném ObjectDoesNotExist hoặc event=None | has_reviewer_access(user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-03` | Phân hoạch | user: P1; active_review_phase: P3 (None) | event.active_review_phase=None, perms={"is_reviewer"} | has_reviewer_access(user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-04` | Phân hoạch | user: P1; permissions: P2 (không có "is_reviewer") | perms={"is_orga"} | has_reviewer_access(user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-05` | Phân hoạch | obj: P2 (bọc .submission); phase: P1 ("all"); reviewer_tracks: P1 (None) | wrapper.submission=sub, proposal_visibility="all", reviewer_tracks=None | has_reviewer_access(user, wrapper) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-06` | Phân hoạch | phase: P1 ("all"); reviewer_tracks: P2 (chứa track_id) & P3 (không chứa track_id) | sub.track_id=3, reviewer_tracks=[3, 4] / [1, 2] | has_reviewer_access(user, sub) | True khi 3 in [3, 4], False khi 3 not in [1, 2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-07` | Phân hoạch | phase: P2 ("assigned"); assigned_reviewers: P1 (có user) & P2 (không có user) | proposal_visibility="assigned" | has_reviewer_access(user, sub) | True khi user nằm trong assigned_reviewers.all(), ngược lại False | Đúng như kết quả mong đợi | **Pass** |
