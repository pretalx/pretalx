# V2-357 · `SubmissionStats.raw_submission_timeline_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 1088–1112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_357_SubmissionStats_raw_submission_timeline_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.submissions``, `Tập bản ghi `ActivityLog` khớp (số ngày khác nhau theo `event.tz`)`, ``self.request.event.tz``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.submissions``, `Tập bản ghi `ActivityLog` khớp (số ngày khác nhau theo `event.tz`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.submissions` | P1: rỗng `[]`; P2: có ≥ 1 submission | không có | độ dài `self.submissions`: 0, 1 |
| Tập bản ghi `ActivityLog` khớp (số ngày khác nhau theo `event.tz`) | P1: 0 ngày (không có log) → `None`; P2: 1 ngày (1 hoặc nhiều log cùng ngày) → `None`; P3: ≥ 2 ngày (liên tiếp hoặc có ngày trống) → danh sách `[{"x", "y"}, ...]` | không có | số ngày khác nhau quanh ngưỡng `len(dates) > 1`: 0, 1 (biên), 2 (cận biên) |
| `self.request.event.tz` | P1: UTC; P2: múi giờ lệch UTC (ví dụ `Asia/Ho_Chi_Minh`, làm đổi ngày địa phương của timestamp) | không có | không có biên số – kiểm tra quy đổi ngày theo múi giờ |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-357-BB-01 | `self.submissions`: P1; `ActivityLog`: P1 | `ActivityLog.objects.filter` và `ContentType.objects.get_for_model` được stub | `submissions=[]`, `logs=[]`, `tz=UTC` | Trả về `None`; lọc với `object_id__in=[]` | Đúng như kết quả mong đợi | Pass |
| V2-357-BB-02 | `self.submissions`: P2; `ActivityLog`: P2; `tz`: P1 | `ActivityLog.objects.filter` trả về 2 log cùng ngày `2026-05-01` (UTC) | `submissions=[s1, s2]`, `logs=[2026-05-01 08:00Z, 2026-05-01 18:00Z]` | Trả về `None` (vì chỉ có 1 ngày khác nhau) | Đúng như kết quả mong đợi | Pass |
| V2-357-BB-03 | `self.submissions`: P2; `ActivityLog`: P3; `tz`: P1 | `ActivityLog.objects.filter` trả về 3 log rải từ `2026-05-01` đến `2026-05-03` (trống `2026-05-02`) | `submissions=[s1, s2, s3]`, `logs=[2026-05-03 10:00Z, 2026-05-01 09:00Z, 2026-05-01 12:00Z]` | `[{"x": "2026-05-01", "y": 2}, {"x": "2026-05-02", "y": 0}, {"x": "2026-05-03", "y": 1}]` | Đúng như kết quả mong đợi | Pass |
| V2-357-BB-04 | `self.submissions`: P2; `ActivityLog`: P3; `tz`: P2 | `event.tz = ZoneInfo("Asia/Ho_Chi_Minh")` (+07:00); 2 log cùng ngày UTC `2026-05-01` nhưng cách qua mốc 17:00Z | `logs=[2026-05-01 10:00Z, 2026-05-01 20:00Z]` | Quy đổi sang `2026-05-01` và `2026-05-02` → `[{"x": "2026-05-01", "y": 1}, {"x": "2026-05-02", "y": 1}]` | Đúng như kết quả mong đợi | Pass |
