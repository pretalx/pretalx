# Kiểm thử Hộp đen hợp nhất — V2-357 (`SubmissionStats.raw_submission_timeline_data`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_357_SubmissionStats_raw_submission_timeline_data.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.submissions | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | độ dài `self.submissions`: 0, 1 |
| Tập bản ghi ActivityLog khớp (số ngày khác nhau theo event.tz) | Ngày (bước nhảy 1 ngày) | mốc ngày giữa miền hợp lệ | số ngày khác nhau quanh ngưỡng len(dates) > 1: 0, 1 (biên), 2 (cận biên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.request.event.tz.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.submissions | P1: rỗng []; P2: có ≥ 1 submission | không có |
| Tập bản ghi ActivityLog khớp (số ngày khác nhau theo event.tz) | P1: 0 ngày (không có log) → None; P2: 1 ngày (1 hoặc nhiều log cùng ngày) → None; P3: ≥ 2 ngày (liên tiếp hoặc có ngày trống) → danh sách [{"x", "y"}, ...] | không có |
| Self.request.event.tz | P1: UTC; P2: múi giờ lệch UTC (ví dụ Asia/Ho_Chi_Minh, làm đổi ngày địa phương của timestamp) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-357-BB-01` | Phân hoạch | self.submissions: P1; ActivityLog: P1 | ActivityLog.objects.filter và ContentType.objects.get_for_model được stub | submissions=[], logs=[], tz=UTC | Trả về None; lọc với object_id__in=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BB-02` | Phân hoạch | self.submissions: P2; ActivityLog: P2; tz: P1 | ActivityLog.objects.filter trả về 2 log cùng ngày 2026-05-01 (UTC) | submissions=[s1, s2], logs=[2026-05-01 08:00Z, 2026-05-01 18:00Z] | Trả về None (vì chỉ có 1 ngày khác nhau) | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BB-03` | Phân hoạch | self.submissions: P2; ActivityLog: P3; tz: P1 | ActivityLog.objects.filter trả về 3 log rải từ 2026-05-01 đến 2026-05-03 (trống 2026-05-02) | submissions=[s1, s2, s3], logs=[2026-05-03 10:00Z, 2026-05-01 09:00Z, 2026-05-01 12:00Z] | [{"x": "2026-05-01", "y": 2}, {"x": "2026-05-02", "y": 0}, {"x": "2026-05-03", "y": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BB-04` | Phân hoạch | self.submissions: P2; ActivityLog: P3; tz: P2 | event.tz = ZoneInfo("Asia/Ho_Chi_Minh") (+07:00); 2 log cùng ngày UTC 2026-05-01 nhưng cách qua mốc 17:00Z | logs=[2026-05-01 10:00Z, 2026-05-01 20:00Z] | Quy đổi sang 2026-05-01 và 2026-05-02 → [{"x": "2026-05-01", "y": 1}, {"x": "2026-05-02", "y": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BVA-01` | Cận biên | số ngày khác nhau = 0 (cận dưới của biên 1) | ActivityLog.objects.filter trả về [] | submissions=[s1], logs=[] | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BVA-02` | Biên | số ngày khác nhau = 1 (đúng biên len(dates) == 1) | ActivityLog.objects.filter trả về 1 log ngày 2026-05-10 | submissions=[s1], logs=[2026-05-10 12:00:00Z] | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BVA-03` | Cận biên | số ngày khác nhau = 2 (cận trên len(dates) == 2, cách nhau +1 ngày) | ActivityLog.objects.filter trả về 2 log ngày 2026-05-10 và 2026-05-11 | submissions=[s1, s2], logs=[2026-05-10 12:00:00Z, 2026-05-11 12:00:00Z] | Trả về [{"x": "2026-05-10", "y": 1}, {"x": "2026-05-11", "y": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BVA-04` | Biên | khoảng cách ngày ở biên cuối ngày / đầu ngày kế tiếp (23:59:59 → +1 giây = 00:00:00 ngày sau) | event.tz = UTC | logs=[2026-05-10 23:59:59Z, 2026-05-11 00:00:00Z] | Tách thành 2 ngày khác nhau: [{"x": "2026-05-10", "y": 1}, {"x": "2026-05-11", "y": 1}] | Đúng như kết quả mong đợi | **Pass** |
