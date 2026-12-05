# Kiểm thử Hộp đen hợp nhất — V2-376 (`Schedule.previous_schedule`)

- **File nguồn:** `src/pretalx/schedule/models/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_376_Schedule_previous_schedule.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.published | int / miền có thứ tự (ε = 1) | mức bình thường giữa vùng hợp lệ | published của bản khác: self-1s, =self, self+1s |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Các schedule khác của event.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.published | P1: None (WIP); P2: có thời điểm | — |
| Các schedule khác của event | P1: có bản publish trước; P2: không có | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U387-BB-01` | Phân hoạch | published: P1; others: P1 | v1 (t1), v2 (t2>t1), WIP | wip.previous_schedule | v2 | Đúng như kết quả mong đợi | **Pass** |
| `U387-BB-02` | Phân hoạch | published: P2; others: P2 | v1 là bản đầu tiên (chỉ có thêm WIP) | v1.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
| `U387-BB-03` | Biên | published khác = self | v1.published == v2.published | v2.previous_schedule | None (published__lt nghiêm ngặt) | Đúng như kết quả mong đợi | **Pass** |
| `U387-BB-04` | Cận biên | published khác = self-1s | v1.published = v2.published - 1s | v2.previous_schedule | v1 | Đúng như kết quả mong đợi | **Pass** |
| `U387-BB-05` | Cận biên | published khác = self+1s | v1.published = v2.published + 1s (không bản nào khác) | v2.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
