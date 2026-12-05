# V2-357 · `SubmissionStats.raw_submission_timeline_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 1088–1112)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_357_SubmissionStats_raw_submission_timeline_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.submissions``, `Tập bản ghi `ActivityLog` khớp (số ngày khác nhau theo `event.tz`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self.request.event.tz``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.submissions`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `self.submissions`: 0, 1 | Xét biên mạnh (OFAT) |
| `Tập bản ghi `ActivityLog` khớp (số ngày khác nhau theo `event.tz`)` | date (YYYY-MM-DD) (`ε = 1 ngày`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số ngày khác nhau quanh ngưỡng `len(dates) > 1`: 0, 1 (biên), 2 (cận biên) | Xét biên mạnh (OFAT) |
| ``self.request.event.tz`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-357-BVA-01 | Cận biên | số ngày khác nhau = 0 (cận dưới của biên `1`) | `ActivityLog.objects.filter` trả về `[]` | `submissions=[s1]`, `logs=[]` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-357-BVA-02 | Biên | số ngày khác nhau = 1 (đúng biên `len(dates) == 1`) | `ActivityLog.objects.filter` trả về 1 log ngày `2026-05-10` | `submissions=[s1]`, `logs=[2026-05-10 12:00:00Z]` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-357-BVA-03 | Cận biên | số ngày khác nhau = 2 (cận trên `len(dates) == 2`, cách nhau +1 ngày) | `ActivityLog.objects.filter` trả về 2 log ngày `2026-05-10` và `2026-05-11` | `submissions=[s1, s2]`, `logs=[2026-05-10 12:00:00Z, 2026-05-11 12:00:00Z]` | Trả về `[{"x": "2026-05-10", "y": 1}, {"x": "2026-05-11", "y": 1}]` | Đúng như kết quả mong đợi | Pass |
| V2-357-BVA-04 | Biên | khoảng cách ngày ở biên cuối ngày / đầu ngày kế tiếp (`23:59:59` → `+1 giây` = `00:00:00` ngày sau) | `event.tz = UTC` | `logs=[2026-05-10 23:59:59Z, 2026-05-11 00:00:00Z]` | Tách thành 2 ngày khác nhau: `[{"x": "2026-05-10", "y": 1}, {"x": "2026-05-11", "y": 1}]` | Đúng như kết quả mong đợi | Pass |
