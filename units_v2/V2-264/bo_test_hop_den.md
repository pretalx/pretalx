# Kiểm thử Hộp đen hợp nhất — V2-264 (`QuestionColumnMixin.get_questions`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_264_QuestionColumnMixin_get_questions.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Mã người dùng (user.pk) | Số nguyên (bước nhảy 1) | 5 | 0 (biên dưới không hợp lệ), 1 (biên nhỏ nhất hợp lệ), 2 (cận biên trên của 1) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sự kiện (event), Người dùng (user), Loại mục tiêu câu hỏi (cls.question_target).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sự kiện (event) | P1: Có đối tượng sự kiện hợp lệ; P2: Không có (None) | không có |
| Người dùng (user) | P1: Có đối tượng người dùng hợp lệ; P2: Không có (None) | không có |
| Mã người dùng (user.pk) | P1: Số nguyên từ 1 trở lên | P2: Rỗng (None) hoặc bằng 0 |
| Loại mục tiêu câu hỏi (cls.question_target) | P1: Chuỗi phân loại hợp lệ (ví dụ "submission", "speaker") | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-264-BB-01` | Phân hoạch | event: P2; user: P1 | Lớp con có question_target = "submission" | get_questions(None, User(pk=5)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-02` | Phân hoạch | event: P1; user: P2 | Lớp con có question_target = "submission" | get_questions(event, None) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-03` | Phân hoạch | event: P1; user.pk: P2 (None) | Lớp con có question_target = "submission" | get_questions(event, User(pk=None)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-04` | Phân hoạch | event: P1; user: P1; user.pk: P1; question_target: P1 | Lớp con có question_target = "speaker", questions_for_user stubbed | get_questions(event, User(pk=5)) | Kết quả từ questions_for_user(event, user).filter(target="speaker") | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-05` | Biên | user.pk = 0 (biên dưới không hợp lệ) | Lớp con có question_target = "submission" | get_questions(event, User(pk=0)) | [] (không gọi questions_for_user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-06` | Biên | user.pk = 1 (biên nhỏ nhất hợp lệ) | Lớp con có question_target = "submission", questions_for_user stubbed | get_questions(event, User(pk=1)) | Gọi questions_for_user(event, user).filter(target="submission") và trả về ["submission:1"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-07` | Cận biên | user.pk = 2 (cận biên trên của 1) | Lớp con có question_target = "submission", questions_for_user stubbed | get_questions(event, User(pk=2)) | Gọi questions_for_user(event, user).filter(target="submission") và trả về ["submission:2"] | Đúng như kết quả mong đợi | **Pass** |
