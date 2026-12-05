# Bộ kiểm thử Hộp đen hợp nhất — V2-318 (`SubmissionValuesMixin.get_filter_options`)

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_318_SubmissionValuesMixin_get_filter_options.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user`, `quyền xem speaker`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: user đã lưu (pk) chỉ là reviewer; P2: user đã lưu không phải 'chỉ reviewer' (orga/reviewer kiêm can_change_submissions) | P3: None; P4: user chưa lưu (pk=None) | không có biên số – chỉ phân hoạch |
| `quyền xem speaker` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có orga_list hoặc reviewer_list_speakerprofile; P2: không | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U246-BB-01` | Phân hoạch | user: P1; quyền xem speaker: P1 | user chỉ thuộc team reviewer giới hạn Track1, có person.reviewer_list_speakerprofile | SubmissionTable.get_filter_options(event, user) | options['limit_tracks']==user.get_reviewer_tracks(event) (chứa Track1); options['can_view_speakers'] True; giữ các khóa từ super() | Đúng như kết quả mong đợi | **Pass** |
| `U246-BB-02` | Phân hoạch | user: P2; quyền xem speaker: P2 | user thuộc team reviewer + can_change_submissions, không có quyền xem speaker | get_filter_options(event, user) | 'limit_tracks' không có trong options; options['can_view_speakers'] False | Đúng như kết quả mong đợi | **Pass** |
| `U246-BB-03` | Phân hoạch | user: P3 | - | get_filter_options(event, None) | options['can_view_speakers'] False; không có 'limit_tracks' | Đúng như kết quả mong đợi | **Pass** |
| `U246-BB-04` | Phân hoạch | user: P4 | User() chưa lưu | get_filter_options(event, user) | can_view_speakers False; không có 'limit_tracks'; không truy vấn quyền | Đúng như kết quả mong đợi | **Pass** |
