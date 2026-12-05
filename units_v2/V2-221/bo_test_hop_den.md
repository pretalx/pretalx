# Kiểm thử Hộp đen hợp nhất — V2-221 (`ScheduleViewSet.get_exporter`)

- **File nguồn:** `src/pretalx/api/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_221_ScheduleViewSet_get_exporter.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Name / kết quả get_schedule_exporter_content(request, name, schedule) | P1: exporter hợp lệ, get_schedule_exporter_content trả về HttpResponse truthy → trả về response | P2: exporter không tồn tại hoặc không có nội dung (get_schedule_exporter_content trả về None) → Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-221-BB-01` | Phân hoạch | name / kết quả exporter: P1 | self.get_object() trả về schedule; get_schedule_exporter_content trả về HttpResponse("ics-data") | get_exporter(request, event="demo", pk=1, name="schedule.ics") | Trả về đúng đối tượng HttpResponse("ics-data") | Đúng như kết quả mong đợi | **Pass** |
| `V2-221-BB-02` | Phân hoạch | name / kết quả exporter: P2 | self.get_object() trả về schedule; get_schedule_exporter_content trả về None | get_exporter(request, event="demo", pk=1, name="unknown") | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
