# U246 · `SubmissionValuesMixin.get_filter_options` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 178–183)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U246_SubmissionValuesMixin_get_filter_options.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `user`, `quyền xem speaker`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| user | P1: user đã lưu (pk) chỉ là reviewer; P2: user đã lưu không phải 'chỉ reviewer' (orga/reviewer kiêm can_change_submissions) | P3: None; P4: user chưa lưu (pk=None) | không có biên số – chỉ phân hoạch |
| quyền xem speaker | P1: có orga_list hoặc reviewer_list_speakerprofile; P2: không | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U246-BB-01 | user: P1; quyền xem speaker: P1 | user chỉ thuộc team reviewer giới hạn Track1, có person.reviewer_list_speakerprofile | SubmissionTable.get_filter_options(event, user) | options['limit_tracks']==user.get_reviewer_tracks(event) (chứa Track1); options['can_view_speakers'] True; giữ các khóa từ super() | Đúng như kết quả mong đợi | Pass |
| U246-BB-02 | user: P2; quyền xem speaker: P2 | user thuộc team reviewer + can_change_submissions, không có quyền xem speaker | get_filter_options(event, user) | 'limit_tracks' không có trong options; options['can_view_speakers'] False | Đúng như kết quả mong đợi | Pass |
| U246-BB-03 | user: P3 | - | get_filter_options(event, None) | options['can_view_speakers'] False; không có 'limit_tracks' | Đúng như kết quả mong đợi | Pass |
| U246-BB-04 | user: P4 | User() chưa lưu | get_filter_options(event, user) | can_view_speakers False; không có 'limit_tracks'; không truy vấn quyền | Đúng như kết quả mong đợi | Pass |
