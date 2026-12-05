# Bộ kiểm thử Hộp đen hợp nhất — V2-092 (`merged_speaker_availabilities`)

- **File nguồn:** `src/pretalx/schedule/domain/availability.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_092_merged_speaker_availabilities.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `số speaker có availability (speaker_sets)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số speaker có avail: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `talk.submission`, `availability.person`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `talk.submission` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có submission | P2: None (break – bị loại khỏi talks) | Không có biên số – chỉ phân hoạch |
| `số speaker có availability (speaker_sets)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: 0 → []; P2: 1 → union; P3: >=2 → intersection | - | số speaker có avail: 0, 1, 2 |
| `availability.person` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có person; P2: null (room/event avail – bị bỏ) | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U174-BB-01` | Phân hoạch | submission: P1; speaker_sets: P2; person: P2 | Talk T1 có speaker A, B; A có avail 10-12, B không có; room có availability (person=None) 08-20 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-12:00]; room avail bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-02` | Phân hoạch | submission: P1; speaker_sets: P3; person: P1 | Talk T1 có speaker A: 10-11; B: 12-13 (rời nhau) | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-03` | Phân hoạch | submission: P2 | Schedule có slot break không submission và talk T1 | merged_speaker_availabilities(schedule) | Slot break không có trong result | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-04` | Biên | speaker_sets: P1 / 0 | Talk T1 có speaker không availability | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-05` | Cận biên | speaker_sets: P2 / 1 | Speaker A có avail 10:00-12:00 và 11:00-13:00 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-13:00] (union) | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-06` | Cận biên | speaker_sets: P3 / 2 (giao nhau) | A: 10-14; B: 12-16 | merged_speaker_availabilities(schedule) (talk có A,B) | result[T1.id] == [Availability 12:00-14:00] | Đúng như kết quả mong đợi | **Pass** |
