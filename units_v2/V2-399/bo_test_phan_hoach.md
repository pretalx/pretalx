# V2-399 · `validate_speaker_on_talk` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/validators/feedback.py` (dòng 8–12)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_399_validate_speaker_on_talk.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `talk`, `speaker`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| talk | P1: talk là None (falsy) → bỏ qua kiểm tra; P2: talk là đối tượng Submission hợp lệ (truthy) | không có (lỗi phụ thuộc quan hệ với speaker) | không có biên số/độ dài/ngày-giờ – chỉ phân hoạch |
| speaker | P1: speaker là None (falsy) → bỏ qua kiểm tra; P2: speaker thuộc danh sách talk.speakers (`exists() == True`) → hợp lệ | P3: speaker không thuộc danh sách talk.speakers (`exists() == False`) → ValidationError | không có biên số/độ dài/ngày-giờ – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-399-BB-01 | talk: P1; speaker: P2 | speaker có pk=10 | validate_speaker_on_talk(talk=None, speaker=speaker) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-399-BB-02 | talk: P2; speaker: P1 | talk có danh sách speakers=[pk=10] | validate_speaker_on_talk(talk=talk, speaker=None) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-399-BB-03 | talk: P1; speaker: P1 | Không | validate_speaker_on_talk(talk=None, speaker=None) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-399-BB-04 | talk: P2; speaker: P2 | talk có danh sách speakers=[pk=10, pk=20]; speaker có pk=10 | validate_speaker_on_talk(talk=talk, speaker=speaker) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-399-BB-05 | talk: P2; speaker: P3 | talk có danh sách speakers=[pk=10]; speaker có pk=99 | validate_speaker_on_talk(talk=talk, speaker=speaker) | ValidationError với `message_dict == {"speaker": ["This speaker is not a speaker of the given submission."]}` | Đúng như kết quả mong đợi | Pass |
