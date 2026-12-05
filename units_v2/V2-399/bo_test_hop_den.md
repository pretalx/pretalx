# Bộ kiểm thử Hộp đen hợp nhất — V2-399 (`validate_speaker_on_talk`)

- **File nguồn:** `src/pretalx/submission/validators/feedback.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_399_validate_speaker_on_talk.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `talk`, `speaker`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `talk` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: talk là None (falsy) → bỏ qua kiểm tra; P2: talk là đối tượng Submission hợp lệ (truthy) | không có (lỗi phụ thuộc quan hệ với speaker) | không có biên số/độ dài/ngày-giờ – chỉ phân hoạch |
| `speaker` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: speaker là None (falsy) → bỏ qua kiểm tra; P2: speaker thuộc danh sách talk.speakers (exists() == True) → hợp lệ | P3: speaker không thuộc danh sách talk.speakers (exists() == False) → ValidationError | không có biên số/độ dài/ngày-giờ – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-399-BB-01` | Phân hoạch | talk: P1; speaker: P2 | speaker có pk=10 | validate_speaker_on_talk(talk=None, speaker=speaker) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-399-BB-02` | Phân hoạch | talk: P2; speaker: P1 | talk có danh sách speakers=[pk=10] | validate_speaker_on_talk(talk=talk, speaker=None) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-399-BB-03` | Phân hoạch | talk: P1; speaker: P1 | Không | validate_speaker_on_talk(talk=None, speaker=None) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-399-BB-04` | Phân hoạch | talk: P2; speaker: P2 | talk có danh sách speakers=[pk=10, pk=20]; speaker có pk=10 | validate_speaker_on_talk(talk=talk, speaker=speaker) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-399-BB-05` | Phân hoạch | talk: P2; speaker: P3 | talk có danh sách speakers=[pk=10]; speaker có pk=99 | validate_speaker_on_talk(talk=talk, speaker=speaker) | ValidationError với message_dict == {'speaker': ['This speaker is not a speaker of the given submission.']} | Đúng như kết quả mong đợi | **Pass** |
