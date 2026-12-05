# Kiểm thử Hộp đen hợp nhất — V2-393 (`Submission.display_title_with_speakers`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_393_Submission_display_title_with_speakers.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.sorted_speakers | P1: rỗng ([], không có diễn giả); P2: không rỗng (có >= 1 diễn giả) | — |
| Self.title | P1: tiêu đề không rỗng (vd. "Intro to Python"); P2: tiêu đề rỗng "" | — |
| Self.display_speaker_names | P1: tên diễn giả (vd. "Alice, Bob") | — |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-393-BB-01` | Phân hoạch | sorted_speakers: P1; title: P1 | phrases.base mặc định | title="Intro to Python", sorted_speakers=[], display_speaker_names="" | Tiêu đề bọc ngoặc kép mở/đóng, không có hậu tố "by ..." | Đúng như kết quả mong đợi | **Pass** |
| `V2-393-BB-02` | Phân hoạch | sorted_speakers: P2; title: P1; display_speaker_names: P1 | phrases.base mặc định, ngôn ngữ "en" | title="Intro to Python", sorted_speakers=[speaker1], display_speaker_names="Alice, Bob" | "{quotation_open}Intro to Python{quotation_close} by Alice, Bob" | Đúng như kết quả mong đợi | **Pass** |
| `V2-393-BB-03` | Phân hoạch | sorted_speakers: P1; title: P2 | phrases.base mặc định | title="", sorted_speakers=[], display_speaker_names="" | "{quotation_open}{quotation_close}" | Đúng như kết quả mong đợi | **Pass** |
