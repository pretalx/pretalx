# Bộ kiểm thử Hộp đen hợp nhất — V2-357 (`SubmissionStats.raw_submission_timeline_data`)

- **File nguồn:** `src/pretalx/orga/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_357_SubmissionStats_raw_submission_timeline_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.submissions` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `self.submissions`: 0, 1.
  - `Tập bản ghi ActivityLog khớp (số ngày khác nhau theo event.tz)` — Kiểu/bước: `date (ε = 1 ngày)`, `nom`: `mốc ngày giữa miền hợp lệ`, Biên & cận biên: số ngày khác nhau quanh ngưỡng len(dates) > 1: 0, 1 (biên), 2 (cận biên).
  - `Tập bản ghi `ActivityLog` khớp (số ngày khác nhau theo `event.tz`)` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số ngày khác nhau quanh ngưỡng `len(dates) > 1`: 0, 1 (biên), 2 (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.event.tz`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.submissions` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng []; P2: có ≥ 1 submission | không có | độ dài `self.submissions`: 0, 1 |
| `Tập bản ghi ActivityLog khớp (số ngày khác nhau theo event.tz)` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: 0 ngày (không có log) → None; P2: 1 ngày (1 hoặc nhiều log cùng ngày) → None; P3: ≥ 2 ngày (liên tiếp hoặc có ngày trống) → danh sách [{"x", "y"}, ...] | không có | số ngày khác nhau quanh ngưỡng len(dates) > 1: 0, 1 (biên), 2 (cận biên) |
| `self.request.event.tz` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: UTC; P2: múi giờ lệch UTC (ví dụ Asia/Ho_Chi_Minh, làm đổi ngày địa phương của timestamp) | không có | Không có biên số – chỉ phân hoạch |
| `Tập bản ghi `ActivityLog` khớp (số ngày khác nhau theo `event.tz`)` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số ngày khác nhau quanh ngưỡng `len(dates) > 1`: 0, 1 (biên), 2 (cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-357-BB-01` | Phân hoạch | self.submissions: P1; ActivityLog: P1 | ActivityLog.objects.filter và ContentType.objects.get_for_model được stub | submissions=[], logs=[], tz=UTC | Trả về None; lọc với object_id__in=[] | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BB-02` | Phân hoạch | self.submissions: P2; ActivityLog: P2; tz: P1 | ActivityLog.objects.filter trả về 2 log cùng ngày 2026-05-01 (UTC) | submissions=[s1, s2], logs=[2026-05-01 08:00Z, 2026-05-01 18:00Z] | Trả về None (vì chỉ có 1 ngày khác nhau) | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BB-03` | Phân hoạch | self.submissions: P2; ActivityLog: P3; tz: P1 | ActivityLog.objects.filter trả về 3 log rải từ 2026-05-01 đến 2026-05-03 (trống 2026-05-02) | submissions=[s1, s2, s3], logs=[2026-05-03 10:00Z, 2026-05-01 09:00Z, 2026-05-01 12:00Z] | [{"x": "2026-05-01", "y": 2}, {"x": "2026-05-02", "y": 0}, {"x": "2026-05-03", "y": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BB-04` | Phân hoạch | self.submissions: P2; ActivityLog: P3; tz: P2 | event.tz = ZoneInfo("Asia/Ho_Chi_Minh") (+07:00); 2 log cùng ngày UTC 2026-05-01 nhưng cách qua mốc 17:00Z | logs=[2026-05-01 10:00Z, 2026-05-01 20:00Z] | Quy đổi sang 2026-05-01 và 2026-05-02 → [{"x": "2026-05-01", "y": 1}, {"x": "2026-05-02", "y": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BVA-01` | Cận biên | số ngày khác nhau = 0 (cận dưới của biên 1) | ActivityLog.objects.filter trả về [] | submissions=[s1], logs=[] | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BVA-02` | Biên | số ngày khác nhau = 1 (đúng biên len(dates) == 1) | ActivityLog.objects.filter trả về 1 log ngày 2026-05-10 | submissions=[s1], logs=[2026-05-10 12:00:00Z] | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BVA-03` | Cận biên | số ngày khác nhau = 2 (cận trên len(dates) == 2, cách nhau +1 ngày) | ActivityLog.objects.filter trả về 2 log ngày 2026-05-10 và 2026-05-11 | submissions=[s1, s2], logs=[2026-05-10 12:00:00Z, 2026-05-11 12:00:00Z] | Trả về [{"x": "2026-05-10", "y": 1}, {"x": "2026-05-11", "y": 1}] | Đúng như kết quả mong đợi | **Pass** |
| `V2-357-BVA-04` | Biên | khoảng cách ngày ở biên cuối ngày / đầu ngày kế tiếp (23:59:59 → +1 giây = 00:00:00 ngày sau) | event.tz = UTC | logs=[2026-05-10 23:59:59Z, 2026-05-11 00:00:00Z] | Tách thành 2 ngày khác nhau: [{"x": "2026-05-10", "y": 1}, {"x": "2026-05-11", "y": 1}] | Đúng như kết quả mong đợi | **Pass** |
