# U174 · `merged_speaker_availabilities` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/availability.py` (dòng 24–53)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U174_merged_speaker_availabilities.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `số speaker có availability (speaker_sets)`, `talk.submission`, `availability.person`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`số speaker có availability (speaker_sets)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| talk.submission | P1: có submission | P2: None (break – bị loại khỏi talks) | không có biên số – chỉ phân hoạch |
| số speaker có availability (speaker_sets) | P1: 0 → []; P2: 1 → union; P3: >=2 → intersection |  | số speaker có avail: 0, 1, 2 |
| availability.person | P1: có person; P2: null (room/event avail – bị bỏ) |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U174-BB-01 | submission: P1; speaker_sets: P2; person: P2 | Talk T1 có speaker A, B; A có avail 10-12, B không có; room có availability (person=None) 08-20 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-12:00]; room avail bị bỏ qua | Đúng như kết quả mong đợi | Pass |
| U174-BB-02 | submission: P1; speaker_sets: P3; person: P1 | Talk T1 có speaker A: 10-11; B: 12-13 (rời nhau) | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | Pass |
| U174-BB-03 | submission: P2 | Schedule có slot break không submission và talk T1 | merged_speaker_availabilities(schedule) | Slot break không có trong result | Đúng như kết quả mong đợi | Pass |
