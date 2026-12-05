# Bộ kiểm thử Hộp đen hợp nhất — V2-264 (`QuestionColumnMixin.get_questions`)

- **File nguồn:** `src/pretalx/common/tables/table.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_264_QuestionColumnMixin_get_questions.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `user` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `user.pk` (`int`): `0` (biên dưới falsy), `1` (cận biên dưới truthy).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đối tượng event hợp lệ (truthy); P2: None (falsy) → [] | không có | Không có biên số – chỉ phân hoạch |
| `user` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: đối tượng có user.pk truthy (≥1); P2: None → []; P3: đối tượng có user.pk falsy (None/0) → [] | không có | `user.pk` (`int`): `0` (biên dưới falsy), `1` (cận biên dưới truthy) |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-264-BB-01` | Phân hoạch | event: P2; user: P1 | Lớp con có question_target = "submission" | get_questions(None, User(pk=5)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-02` | Phân hoạch | event: P1; user: P2 | Lớp con có question_target = "submission" | get_questions(event, None) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-03` | Phân hoạch | event: P1; user: P3 | Lớp con có question_target = "submission" | get_questions(event, User(pk=None)) | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-04` | Phân hoạch | event: P1; user: P1 | Lớp con có question_target = "speaker", questions_for_user stubbed | get_questions(event, User(pk=5)) | Kết quả từ questions_for_user(event, user).filter(target="speaker") | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-05` | Biên | user.pk = 0 (biên dưới falsy) | Lớp con có question_target = "submission" | get_questions(event, User(pk=0)) | [] (không gọi questions_for_user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-264-BB-06` | Cận biên | user.pk = 1 (cận biên dưới truthy) | Lớp con có question_target = "submission", questions_for_user stubbed | get_questions(event, User(pk=1)) | Gọi questions_for_user(event, user).filter(target="submission") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
