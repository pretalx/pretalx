# Kiểm thử Hộp đen hợp nhất — V2-099 (`has_reviewer_access`)

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_099_has_reviewer_access.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User | P1: người dùng đã đăng nhập (is_anonymous=False) | P2: None hoặc is_anonymous=True → False |
| Obj | P1: trực tiếp có .event hợp lệ; P2: đối tượng bọc có .submission chứa .event hợp lệ | P3: obj.event là None hoặc ném AttributeError/ObjectDoesNotExist → False |
| Event.active_review_phase | P1: proposal_visibility == "all"; P2: proposal_visibility == "assigned" (khác "all") | P3: None → False |
| User.get_permissions_for_event(event) | P1: chứa "is_reviewer" | P2: không chứa "is_reviewer" → False |
| User.get_reviewer_tracks(event) | P1: None (tất cả track → True); P2: tập chứa obj.track_id → True; P3: tập không chứa obj.track_id → False | — |
| Obj.assigned_reviewers.all() | P1: chứa user → True; P2: không chứa user → False | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-099-BB-01` | Phân hoạch | user: P2 (None và is_anonymous=True) | obj hợp lệ | has_reviewer_access(None, obj) và has_reviewer_access(anon_user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-02` | Phân hoạch | user: P1; obj: P3 (event ném ObjectDoesNotExist / None) | obj ném ObjectDoesNotExist hoặc event=None | has_reviewer_access(user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-03` | Phân hoạch | user: P1; active_review_phase: P3 (None) | event.active_review_phase=None, perms={"is_reviewer"} | has_reviewer_access(user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-04` | Phân hoạch | user: P1; permissions: P2 (không có "is_reviewer") | perms={"is_orga"} | has_reviewer_access(user, obj) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-05` | Phân hoạch | obj: P2 (bọc .submission); phase: P1 ("all"); reviewer_tracks: P1 (None) | wrapper.submission=sub, proposal_visibility="all", reviewer_tracks=None | has_reviewer_access(user, wrapper) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-06` | Phân hoạch | phase: P1 ("all"); reviewer_tracks: P2 (chứa track_id) & P3 (không chứa track_id) | sub.track_id=3, reviewer_tracks=[3, 4] / [1, 2] | has_reviewer_access(user, sub) | True khi 3 in [3, 4], False khi 3 not in [1, 2] | Đúng như kết quả mong đợi | **Pass** |
| `V2-099-BB-07` | Phân hoạch | phase: P2 ("assigned"); assigned_reviewers: P1 (có user) & P2 (không có user) | proposal_visibility="assigned" | has_reviewer_access(user, sub) | True khi user nằm trong assigned_reviewers.all(), ngược lại False | Đúng như kết quả mong đợi | **Pass** |
