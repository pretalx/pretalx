# Bộ kiểm thử Hộp đen hợp nhất — V2-220 (`ScheduleViewSet.redirect_version`)

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_220_ScheduleViewSet_redirect_version.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.query_params (latest, version)`, `Trạng thái lịch & quyền xem (schedule, self.has_perm("view", schedule))`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.query_params (latest, version)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: latest truthy (ưu tiên "latest"); P2: latest falsy/vắng mặt, version là chuỗi phiên bản; P3: cả latest và version đều vắng mặt (None) | — | không có biên số – chỉ phân hoạch |
| `Trạng thái lịch & quyền xem (schedule, self.has_perm("view", schedule))` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: tìm thấy schedule và has_perm("view", schedule) == True → HttpResponse 200 text/plain | P2: không tìm thấy schedule (None) → Http404; P3: tìm thấy schedule nhưng has_perm == False → Http404 | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-220-BB-01` | Phân hoạch | query_params: P1 (latest truthy); lịch & quyền: P1 | get_schedule(event, "latest") trả về schedule(pk=42); has_perm("view", schedule) == True | redirect_version(request(query_params={"latest": "1", "version": "1.0"}), event="demo") | HttpResponse status 200, content_type="text/plain", body là URL tuyệt đối tới api:schedule-detail (pk=42) | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-02` | Phân hoạch | query_params: P2 (version cụ thể); lịch & quyền: P1 | get_schedule(event, "1.0") trả về schedule(pk=7); has_perm("view", schedule) == True | redirect_version(request(query_params={"version": "1.0"}), event="demo") | HttpResponse status 200, content_type="text/plain", body là URL tuyệt đối tới api:schedule-detail (pk=7) | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-03` | Phân hoạch | query_params: P3 (không có latest/version); lịch & quyền: P2 (schedule=None) | get_schedule(event, None) trả về None | redirect_version(request(query_params={}), event="demo") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-04` | Phân hoạch | query_params: P2; lịch & quyền: P3 (has_perm=False) | get_schedule(event, "1.0") trả về schedule(pk=7); has_perm("view", schedule) == False | redirect_version(request(query_params={"version": "1.0"}), event="demo") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
