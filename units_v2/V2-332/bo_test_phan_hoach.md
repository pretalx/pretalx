# V2-332 · `EventDashboardView.reviews_missing` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 195–203)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_332_EventDashboardView_reviews_missing.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.request.user` & `self.request.event` (vai trò reviewer qua `user_reviewer_teams_in_event`)`, `Tập bài chưa review của user trong event (khi P2)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.user` & `self.request.event` (vai trò reviewer qua `user_reviewer_teams_in_event`) | P1: không thuộc reviewer team nào (rỗng); P2: thuộc ít nhất 1 reviewer team (không rỗng) | không có | không có biên số – chỉ phân hoạch |
| Tập bài chưa review của user trong event (khi P2) | P1: có bài chưa review (`count() > 0`); P2: không còn bài chưa review (`count() == 0`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-332-BB-01 | Vai trò reviewer: P1 (không phải reviewer) | `user_reviewer_teams_in_event` trả `[]` | `view.reviews_missing` | Trả về `0`, không gọi `unreviewed_submissions_for_user` | Đúng như kết quả mong đợi | Pass |
| V2-332-BB-02 | Vai trò reviewer: P2; bài chưa review: P1 | `user_reviewer_teams_in_event` trả `[team]`; `unreviewed_submissions_for_user(...).count()` trả `5` | `view.reviews_missing` | Trả về `5` | Đúng như kết quả mong đợi | Pass |
| V2-332-BB-03 | Vai trò reviewer: P2; bài chưa review: P2 | `user_reviewer_teams_in_event` trả `[team]`; `unreviewed_submissions_for_user(...).count()` trả `0` | `view.reviews_missing` | Trả về `0` | Đúng như kết quả mong đợi | Pass |
