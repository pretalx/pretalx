# V2-220 · `ScheduleViewSet.redirect_version` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 143–156)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_220_ScheduleViewSet_redirect_version.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.query_params` (`latest`, `version`)`, `Trạng thái lịch & quyền xem (`schedule`, `self.has_perm("view", schedule)`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.query_params` (`latest`, `version`) | P1: `latest` truthy (ưu tiên `"latest"`); P2: `latest` falsy/vắng mặt, `version` là chuỗi phiên bản; P3: cả `latest` và `version` đều vắng mặt (`None`) | — | không có biên số – chỉ phân hoạch |
| Trạng thái lịch & quyền xem (`schedule`, `self.has_perm("view", schedule)`) | P1: tìm thấy `schedule` và `has_perm("view", schedule) == True` → `HttpResponse` 200 text/plain | P2: không tìm thấy `schedule` (`None`) → `Http404`; P3: tìm thấy `schedule` nhưng `has_perm == False` → `Http404` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-220-BB-01 | `query_params`: P1 (`latest` truthy); lịch & quyền: P1 | `get_schedule(event, "latest")` trả về `schedule(pk=42)`; `has_perm("view", schedule) == True` | `redirect_version(request(query_params={"latest": "1", "version": "1.0"}), event="demo")` | `HttpResponse` status 200, `content_type="text/plain"`, body là URL tuyệt đối tới `api:schedule-detail` (`pk=42`) | Đúng như kết quả mong đợi | Pass |
| V2-220-BB-02 | `query_params`: P2 (`version` cụ thể); lịch & quyền: P1 | `get_schedule(event, "1.0")` trả về `schedule(pk=7)`; `has_perm("view", schedule) == True` | `redirect_version(request(query_params={"version": "1.0"}), event="demo")` | `HttpResponse` status 200, `content_type="text/plain"`, body là URL tuyệt đối tới `api:schedule-detail` (`pk=7`) | Đúng như kết quả mong đợi | Pass |
| V2-220-BB-03 | `query_params`: P3 (không có `latest`/`version`); lịch & quyền: P2 (`schedule=None`) | `get_schedule(event, None)` trả về `None` | `redirect_version(request(query_params={}), event="demo")` | Ném `Http404` | Đúng như kết quả mong đợi | Pass |
| V2-220-BB-04 | `query_params`: P2; lịch & quyền: P3 (`has_perm=False`) | `get_schedule(event, "1.0")` trả về `schedule(pk=7)`; `has_perm("view", schedule) == False` | `redirect_version(request(query_params={"version": "1.0"}), event="demo")` | Ném `Http404` | Đúng như kết quả mong đợi | Pass |
