# V2-204 · `ExporterView.get` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 98–104)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_204_ExporterView_get.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.exporter` / `kwargs["name"]` | P1: `self.exporter` có giá trị → ưu tiên `self.exporter`; P2: `self.exporter` là `None` và có `kwargs["name"]` → dùng `kwargs["name"]` | P3: `self.exporter` là `None` và thiếu `kwargs["name"]` → `KeyError` | không có biên số |
| `self.schedule` / `request.event.wip_schedule` | P1: `self.schedule` có giá trị → dùng `self.schedule`; P2: `self.schedule` là `None` → fallback `request.event.wip_schedule` | không có | không có biên số |
| Kết quả exporter (tồn tại hay không) | P1: tìm thấy nội dung (truthy) → trả về `response` | P2: không tìm thấy (`None`) → `Http404` | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-204-BB-01 | exporter: P1; schedule: P1; response: P1 | `self.exporter="schedule.json"`, `self.schedule=sched`, stub trả về `HttpResponse("ok")` | `ExporterView.get(view, request)` | Trả về `response`, gọi exporter với `("schedule.json", sched)` | Đúng như kết quả mong đợi | Pass |
| V2-204-BB-02 | exporter: P2; schedule: P2; response: P1 | `self.exporter=None`, `self.schedule=None`, `request.event.wip_schedule=wip` | `ExporterView.get(view, request, name="schedule.xml")` | Trả về `response`, gọi exporter với `("schedule.xml", wip)` | Đúng như kết quả mong đợi | Pass |
| V2-204-BB-03 | exporter: P1; schedule: P1; response: P2 | stub `get_schedule_exporter_content` trả về `None` | `ExporterView.get(view, request)` | Ném `Http404` | Đúng như kết quả mong đợi | Pass |
| V2-204-BB-04 | exporter: P3 (Invalid) | `self.exporter=None`, `kwargs` không có `"name"` | `ExporterView.get(view, request)` | Ném `KeyError` | Đúng như kết quả mong đợi | Pass |
