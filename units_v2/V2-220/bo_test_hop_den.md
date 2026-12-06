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
| Tham số latest (request.query_params.get('latest')) | P1: được bật (truthy, vd '1') → ưu tiên tìm lịch 'latest'; P2: vắng mặt hoặc falsy → dùng tham số version | không có |
| Tham số version (request.query_params.get('version')) | P1: chuỗi tên phiên bản (vd '1.0') → tìm lịch theo phiên bản; P2: vắng mặt (None) | không có |
| Slug sự kiện (event) | P1: slug sự kiện hợp lệ ('demo') → tạo URL đích api:schedule-detail | không có |
| Kết quả tìm lịch (get_schedule) | P1: tìm thấy đối tượng lịch có pk → tiếp tục kiểm tra quyền | P2: không tìm thấy lịch (None) → ném Http404 |
| Quyền xem lịch (self.has_perm('view')) | P1: có quyền xem (True) → trả về HttpResponse 200 text/plain | P2: không có quyền xem (False) → ném Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-220-BB-01` | Phân hoạch | latest: P1; version: P1; event: P1; tìm lịch: P1; quyền xem: P1 | get_schedule(event, "latest") trả về schedule(pk=42); has_perm("view", schedule) == True | redirect_version(request(query_params={"latest": "1", "version": "1.0"}), event="demo") | HttpResponse status 200, content_type="text/plain", body là URL tuyệt đối tới api:schedule-detail (pk=42) | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-02` | Phân hoạch | latest: P2; version: P1; event: P1; tìm lịch: P1; quyền xem: P1 | get_schedule(event, "1.0") trả về schedule(pk=7); has_perm("view", schedule) == True | redirect_version(request(query_params={"version": "1.0"}), event="demo") | HttpResponse status 200, content_type="text/plain", body là URL tuyệt đối tới api:schedule-detail (pk=7) | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-03` | Phân hoạch | latest: P2; version: P2; event: P1; tìm lịch: P2 (None) | get_schedule(event, None) trả về None | redirect_version(request(query_params={}), event="demo") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-220-BB-04` | Phân hoạch | latest: P2; version: P1; event: P1; tìm lịch: P1; quyền xem: P2 (False) | get_schedule(event, "1.0") trả về schedule(pk=7); has_perm("view", schedule) == False | redirect_version(request(query_params={"version": "1.0"}), event="demo") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
