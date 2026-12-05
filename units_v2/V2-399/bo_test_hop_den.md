# Kiểm thử Hộp đen hợp nhất — V2-399 (`validate_speaker_on_talk`)

- **File nguồn:** `src/pretalx/submission/validators/feedback.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_399_validate_speaker_on_talk.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Talk | P1: talk là None (falsy) → bỏ qua kiểm tra; P2: talk là đối tượng Submission hợp lệ (truthy) | không có (lỗi phụ thuộc quan hệ với speaker) |
| Speaker | P1: speaker là None (falsy) → bỏ qua kiểm tra; P2: speaker thuộc danh sách talk.speakers (exists() == True) → hợp lệ | P3: speaker không thuộc danh sách talk.speakers (exists() == False) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-399-BB-01` | Phân hoạch | talk: P1; speaker: P2 | speaker có pk=10 | validate_speaker_on_talk(talk=None, speaker=speaker) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-399-BB-02` | Phân hoạch | talk: P2; speaker: P1 | talk có danh sách speakers=[pk=10] | validate_speaker_on_talk(talk=talk, speaker=None) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-399-BB-03` | Phân hoạch | talk: P1; speaker: P1 | Không | validate_speaker_on_talk(talk=None, speaker=None) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-399-BB-04` | Phân hoạch | talk: P2; speaker: P2 | talk có danh sách speakers=[pk=10, pk=20]; speaker có pk=10 | validate_speaker_on_talk(talk=talk, speaker=speaker) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-399-BB-05` | Phân hoạch | talk: P2; speaker: P3 | talk có danh sách speakers=[pk=10]; speaker có pk=99 | validate_speaker_on_talk(talk=talk, speaker=speaker) | ValidationError với message_dict == {'speaker': ['This speaker is not a speaker of the given submission.']} | Đúng như kết quả mong đợi | **Pass** |
