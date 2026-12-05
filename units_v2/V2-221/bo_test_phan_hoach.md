# V2-221 · `ScheduleViewSet.get_exporter` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 225–230)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_221_ScheduleViewSet_get_exporter.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``name` / kết quả `get_schedule_exporter_content(request, name, schedule)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `name` / kết quả `get_schedule_exporter_content(request, name, schedule)` | P1: exporter hợp lệ, `get_schedule_exporter_content` trả về `HttpResponse` truthy → trả về `response` | P2: exporter không tồn tại hoặc không có nội dung (`get_schedule_exporter_content` trả về `None`) → `Http404` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-221-BB-01 | `name` / kết quả exporter: P1 | `self.get_object()` trả về `schedule`; `get_schedule_exporter_content` trả về `HttpResponse("ics-data")` | `get_exporter(request, event="demo", pk=1, name="schedule.ics")` | Trả về đúng đối tượng `HttpResponse("ics-data")` | Đúng như kết quả mong đợi | Pass |
| V2-221-BB-02 | `name` / kết quả exporter: P2 | `self.get_object()` trả về `schedule`; `get_schedule_exporter_content` trả về `None` | `get_exporter(request, event="demo", pk=1, name="unknown")` | Ném `Http404` | Đúng như kết quả mong đợi | Pass |
