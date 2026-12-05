# Kiểm thử Hộp đen hợp nhất — V2-204 (`ExporterView.get`)

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_204_ExporterView_get.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.exporter / tham số bổ sung['name'] | P1: self.exporter có giá trị → ưu tiên self.exporter; P2: self.exporter là None và có kwargs['name'] → dùng kwargs['name'] | P3: self.exporter là None và thiếu kwargs['name'] → KeyError |
| Self.schedule / request.event.wip_schedule | P1: self.schedule có giá trị → dùng self.schedule; P2: self.schedule là None → fallback request.event.wip_schedule | không có |
| Kết quả exporter | P1: trả về response hợp lệ (truthy) → trả về response | P2: trả về None (không tìm thấy) → Http404 |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-204-BB-01` | Phân hoạch | exporter: P1; schedule: P1; response: P1 | self.exporter='schedule.json', self.schedule=sched, stub trả về HttpResponse | ExporterView.get(view, request) | Trả về response, gọi exporter với ('schedule.json', sched) | Đúng như kết quả mong đợi | **Pass** |
| `V2-204-BB-02` | Phân hoạch | exporter: P2; schedule: P2; response: P1 | self.exporter=None, self.schedule=None, wip_schedule=wip | ExporterView.get(view, request, name='schedule.xml') | Trả về response, gọi exporter với ('schedule.xml', wip) | Đúng như kết quả mong đợi | **Pass** |
| `V2-204-BB-03` | Phân hoạch | exporter: P1; schedule: P1; response: P2 | stub trả về None | ExporterView.get(view, request) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-204-BB-04` | Phân hoạch | exporter: P3 (Invalid) | self.exporter=None, thiếu kwargs['name'] | ExporterView.get(view, request) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
