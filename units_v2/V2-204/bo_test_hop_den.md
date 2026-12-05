# Bộ kiểm thử Hộp đen hợp nhất — V2-204 (`ExporterView.get`)

- **File nguồn:** `src/pretalx/agenda/views/schedule.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_204_ExporterView_get.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.exporter / kwargs['name']`, `self.schedule / request.event.wip_schedule`, `Kết quả exporter`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.exporter / kwargs['name']` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: self.exporter có giá trị → ưu tiên self.exporter; P2: self.exporter là None và có kwargs['name'] → dùng kwargs['name'] | P3: self.exporter là None và thiếu kwargs['name'] → KeyError | không có biên số |
| `self.schedule / request.event.wip_schedule` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: self.schedule có giá trị → dùng self.schedule; P2: self.schedule là None → fallback request.event.wip_schedule | không có | không có biên số |
| `Kết quả exporter` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: trả về response hợp lệ (truthy) → trả về response | P2: trả về None (không tìm thấy) → Http404 | không có biên số |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-204-BB-01` | Phân hoạch | exporter: P1; schedule: P1; response: P1 | self.exporter='schedule.json', self.schedule=sched, stub trả về HttpResponse | ExporterView.get(view, request) | Trả về response, gọi exporter với ('schedule.json', sched) | Đúng như kết quả mong đợi | **Pass** |
| `V2-204-BB-02` | Phân hoạch | exporter: P2; schedule: P2; response: P1 | self.exporter=None, self.schedule=None, wip_schedule=wip | ExporterView.get(view, request, name='schedule.xml') | Trả về response, gọi exporter với ('schedule.xml', wip) | Đúng như kết quả mong đợi | **Pass** |
| `V2-204-BB-03` | Phân hoạch | exporter: P1; schedule: P1; response: P2 | stub trả về None | ExporterView.get(view, request) | Ném Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-204-BB-04` | Phân hoạch | exporter: P3 (Invalid) | self.exporter=None, thiếu kwargs['name'] | ExporterView.get(view, request) | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
