# Kiểm thử Hộp đen hợp nhất — V2-264 (`QuestionColumnMixin.get_questions`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_264_QuestionColumnMixin_get_questions.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| User | int / miền có thứ tự (ε = 1) | mức bình thường giữa vùng hợp lệ | `user.pk` (`int`): `0` (biên dưới falsy), `1` (cận biên dưới truthy) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Event.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event | P1: đối tượng event hợp lệ (truthy); P2: None (falsy) → [] | không có |
| User | P1: đối tượng có user.pk truthy (≥1); P2: None → []; P3: đối tượng có user.pk falsy (None/0) → [] | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-264-BB-01` | Phân hoạch | event: P2; user: P1 | Lớp con có question_target = "submission" | get_questions(None, User(pk=5)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-02` | Phân hoạch | event: P1; user: P2 | Lớp con có question_target = "submission" | get_questions(event, None) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-03` | Phân hoạch | event: P1; user: P3 | Lớp con có question_target = "submission" | get_questions(event, User(pk=None)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-04` | Phân hoạch | event: P1; user: P1 | Lớp con có question_target = "speaker", questions_for_user stubbed | get_questions(event, User(pk=5)) | Kết quả từ questions_for_user(event, user).filter(target="speaker") | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-05` | Biên | user.pk = 0 (biên dưới falsy) | Lớp con có question_target = "submission" | get_questions(event, User(pk=0)) | [] (không gọi questions_for_user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-06` | Cận biên | user.pk = 1 (cận biên dưới truthy) | Lớp con có question_target = "submission", questions_for_user stubbed | get_questions(event, User(pk=1)) | Gọi questions_for_user(event, user).filter(target="submission") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
