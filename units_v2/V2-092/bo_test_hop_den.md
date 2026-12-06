# Kiểm thử Hộp đen hợp nhất — V2-092 (`merged_speaker_availabilities`)

- **File nguồn:** `src/pretalx/schedule/domain/availability.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_092_merged_speaker_availabilities.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số diễn giả có lịch rảnh của bài nói | Số lượng phần tử (bước nhảy 1) | 3 diễn giả | `0` (cận biên `1-1`, không thể < 0), `1` (biên `== 1`), `2` (cận biên `1+1`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bài nộp gắn với slot (`talk.submission`), Người gắn với lịch rảnh (`availability.person`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bài nộp gắn với slot (`talk.submission`) | P1: có bài nộp; P2: None (slot nghỉ – bị loại khỏi danh sách xét) | — |
| Số diễn giả có lịch rảnh của bài nói | P1: 0 → []; P2: 1 → hợp (union); P3: >= 2 → giao (intersection) | — |
| Người gắn với lịch rảnh (`availability.person`) | P1: có diễn giả; P2: None (lịch phòng/sự kiện – bị bỏ qua) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-092-BB-01` | Phân hoạch | submission: P1; số diễn giả có lịch rảnh: P2; person: P2 | Talk T1 có speaker A, B; A có avail 10-12, B không có; room có availability (person=None) 08-20 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-12:00]; room avail bị bỏ qua | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-02` | Phân hoạch | submission: P1; số diễn giả có lịch rảnh: P3; person: P1 | Talk T1 có speaker A: 10-11; B: 12-13 (rời nhau) | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-03` | Phân hoạch | submission: P2 | Schedule có slot break không submission và talk T1 | merged_speaker_availabilities(schedule) | Slot break không có trong result | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-04` | Cận biên | số diễn giả có lịch rảnh: 0 (cận biên 1-1; không thể < 0) | Talk T1 có speaker không availability | merged_speaker_availabilities(schedule) | result[T1.id] == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-05` | Biên | số diễn giả có lịch rảnh: 1 (biên == 1) | Speaker A có avail 10:00-12:00 và 11:00-13:00 | merged_speaker_availabilities(schedule) | result[T1.id] == [Availability 10:00-13:00] (union) | Đúng như kết quả mong đợi | **Pass** |
| `V2-092-BB-06` | Cận biên | số diễn giả có lịch rảnh: 2 (cận biên 1+1; giao nhau) | A: 10-14; B: 12-16 | merged_speaker_availabilities(schedule) (talk có A,B) | result[T1.id] == [Availability 12:00-14:00] | Đúng như kết quả mong đợi | **Pass** |
