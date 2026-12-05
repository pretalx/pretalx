# Bộ kiểm thử Hộp đen hợp nhất — V2-393 (`Submission.display_title_with_speakers`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_393_Submission_display_title_with_speakers.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.sorted_speakers`, `self.title`, `self.display_speaker_names`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.sorted_speakers` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: rỗng ([], không có diễn giả); P2: không rỗng (có >= 1 diễn giả) | - | không có biên số – chỉ phân hoạch |
| `self.title` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: tiêu đề không rỗng (vd. "Intro to Python"); P2: tiêu đề rỗng "" | - | không có biên số – chỉ phân hoạch |
| `self.display_speaker_names` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: tên diễn giả (vd. "Alice, Bob") | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-393-BB-01` | Phân hoạch | sorted_speakers: P1; title: P1 | phrases.base mặc định | title="Intro to Python", sorted_speakers=[], display_speaker_names="" | Tiêu đề bọc ngoặc kép mở/đóng, không có hậu tố "by ..." | Đúng như kết quả mong đợi | **Pass** |
| `V2-393-BB-02` | Phân hoạch | sorted_speakers: P2; title: P1; display_speaker_names: P1 | phrases.base mặc định, ngôn ngữ "en" | title="Intro to Python", sorted_speakers=[speaker1], display_speaker_names="Alice, Bob" | "{quotation_open}Intro to Python{quotation_close} by Alice, Bob" | Đúng như kết quả mong đợi | **Pass** |
| `V2-393-BB-03` | Phân hoạch | sorted_speakers: P1; title: P2 | phrases.base mặc định | title="", sorted_speakers=[], display_speaker_names="" | "{quotation_open}{quotation_close}" | Đúng như kết quả mong đợi | **Pass** |
