# Bộ kiểm thử Hộp đen hợp nhất — V2-332 (`EventDashboardView.reviews_missing`)

- **File nguồn:** `src/pretalx/orga/views/dashboard.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_332_EventDashboardView_reviews_missing.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.user & self.request.event (vai trò reviewer qua user_reviewer_teams_in_event)`, `Tập bài chưa review của user trong event (khi P2)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.user & self.request.event (vai trò reviewer qua user_reviewer_teams_in_event)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không thuộc reviewer team nào (rỗng); P2: thuộc ít nhất 1 reviewer team (không rỗng) | không có | không có biên số – chỉ phân hoạch |
| `Tập bài chưa review của user trong event (khi P2)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có bài chưa review (count() > 0); P2: không còn bài chưa review (count() == 0) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-332-BB-01` | Phân hoạch | Vai trò reviewer: P1 (không phải reviewer) | user_reviewer_teams_in_event trả [] | view.reviews_missing | Trả về 0, không gọi unreviewed_submissions_for_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-332-BB-02` | Phân hoạch | Vai trò reviewer: P2; bài chưa review: P1 | user_reviewer_teams_in_event trả [team]; unreviewed_submissions_for_user(...).count() trả 5 | view.reviews_missing | Trả về 5 | Đúng như kết quả mong đợi | **Pass** |
| `V2-332-BB-03` | Phân hoạch | Vai trò reviewer: P2; bài chưa review: P2 | user_reviewer_teams_in_event trả [team]; unreviewed_submissions_for_user(...).count() trả 0 | view.reviews_missing | Trả về 0 | Đúng như kết quả mong đợi | **Pass** |
