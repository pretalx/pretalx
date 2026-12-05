# Kiểm thử Hộp đen hợp nhất — V2-092 (`merged_speaker_availabilities`)

- **File nguồn:** `src/pretalx/schedule/domain/availability.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_092_merged_speaker_availabilities.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số speaker có availability (speaker_sets) | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số speaker có avail: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Talk.submission, Availability.person.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Talk.submission | P1: có submission | P2: None (break – bị loại khỏi talks) |
| Số speaker có availability (speaker_sets) | P1: 0 → []; P2: 1 → union; P3: >=2 → intersection | — |
| Availability.person | P1: có person; P2: null (room/event avail – bị bỏ) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U174-BB-01` | Phân hoạch | submission: P1; speaker_sets: P2; person: P2 | Talk T1 có speaker A, B; A có avail 10-12, B không có; room có availability (person=None) 08-20 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-12:00]; room avail bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-02` | Phân hoạch | submission: P1; speaker_sets: P3; person: P1 | Talk T1 có speaker A: 10-11; B: 12-13 (rời nhau) | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-03` | Phân hoạch | submission: P2 | Schedule có slot break không submission và talk T1 | merged_speaker_availabilities(schedule) | Slot break không có trong result | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-04` | Biên | speaker_sets: P1 / 0 | Talk T1 có speaker không availability | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-05` | Cận biên | speaker_sets: P2 / 1 | Speaker A có avail 10:00-12:00 và 11:00-13:00 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-13:00] (union) | Đúng như kết quả mong đợi | **Pass** |
| `U174-BB-06` | Cận biên | speaker_sets: P3 / 2 (giao nhau) | A: 10-14; B: 12-16 | merged_speaker_availabilities(schedule) (talk có A,B) | result[T1.id] == [Availability 12:00-14:00] | Đúng như kết quả mong đợi | **Pass** |
