# Kiểm thử Hộp đen hợp nhất — V2-220 (`ScheduleViewSet.redirect_version`)

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_220_ScheduleViewSet_redirect_version.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.query_params (latest, version) | P1: latest truthy (ưu tiên "latest"); P2: latest falsy/vắng mặt, version là chuỗi phiên bản; P3: cả latest và version đều vắng mặt (None) | — |
| Trạng thái lịch & quyền xem (schedule, self.has_perm("view", schedule)) | P1: tìm thấy schedule và has_perm("view", schedule) == True → HttpResponse 200 text/plain | P2: không tìm thấy schedule (None) → Http404; P3: tìm thấy schedule nhưng has_perm == False → Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-220-BB-01` | Phân hoạch | query_params: P1 (latest truthy); lịch & quyền: P1 | get_schedule(event, "latest") trả về schedule(pk=42); has_perm("view", schedule) == True | redirect_version(request(query_params={"latest": "1", "version": "1.0"}), event="demo") | HttpResponse status 200, content_type="text/plain", body là URL tuyệt đối tới api:schedule-detail (pk=42) | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-02` | Phân hoạch | query_params: P2 (version cụ thể); lịch & quyền: P1 | get_schedule(event, "1.0") trả về schedule(pk=7); has_perm("view", schedule) == True | redirect_version(request(query_params={"version": "1.0"}), event="demo") | HttpResponse status 200, content_type="text/plain", body là URL tuyệt đối tới api:schedule-detail (pk=7) | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-03` | Phân hoạch | query_params: P3 (không có latest/version); lịch & quyền: P2 (schedule=None) | get_schedule(event, None) trả về None | redirect_version(request(query_params={}), event="demo") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-04` | Phân hoạch | query_params: P2; lịch & quyền: P3 (has_perm=False) | get_schedule(event, "1.0") trả về schedule(pk=7); has_perm("view", schedule) == False | redirect_version(request(query_params={"version": "1.0"}), event="demo") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
