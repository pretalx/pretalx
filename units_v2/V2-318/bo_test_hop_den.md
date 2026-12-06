# Kiểm thử Hộp đen hợp nhất — V2-318 (`SubmissionValuesMixin.get_filter_options`)

- **File nguồn:** `src/pretalx/orga/tables/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_318_SubmissionValuesMixin_get_filter_options.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User | P1: user đã lưu (pk) chỉ là reviewer; P2: user đã lưu không phải 'chỉ reviewer' (orga/reviewer kiêm can_change_submissions) | P3: None; P4: user chưa lưu (pk=None) |
| Quyền xem speaker | P1: có orga_list hoặc reviewer_list_speakerprofile; P2: không | — |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-318-BB-01` | Phân hoạch | user: P1; quyền xem speaker: P1 | user chỉ thuộc team reviewer giới hạn Track1, có person.reviewer_list_speakerprofile | SubmissionTable.get_filter_options(event, user) | options['limit_tracks']==user.get_reviewer_tracks(event) (chứa Track1); options['can_view_speakers'] True; giữ các khóa từ super() | Đúng như kết quả mong đợi | **Pass** |
| `V2-318-BB-02` | Phân hoạch | user: P2; quyền xem speaker: P2 | user thuộc team reviewer + can_change_submissions, không có quyền xem speaker | get_filter_options(event, user) | 'limit_tracks' không có trong options; options['can_view_speakers'] False | Đúng như kết quả mong đợi | **Pass** |
| `V2-318-BB-03` | Phân hoạch | user: P3 | - | get_filter_options(event, None) | options['can_view_speakers'] False; không có 'limit_tracks' | Đúng như kết quả mong đợi | **Pass** |
| `V2-318-BB-04` | Phân hoạch | user: P4 | User() chưa lưu | get_filter_options(event, user) | can_view_speakers False; không có 'limit_tracks'; không truy vấn quyền | Đúng như kết quả mong đợi | **Pass** |
