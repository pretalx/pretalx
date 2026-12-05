# V2-203 · `ScheduleMixin.dispatch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 79–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_203_ScheduleMixin_dispatch.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.GET.get("version")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``request.GET.get("version")``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.GET.get("version")` | P1: không có hoặc rỗng (`None`/`""`) → gọi `super().dispatch(...)`; P2: chuỗi khác rỗng và `reverse` khớp URL → `HttpResponsePermanentRedirect` (301) | P3: chuỗi khác rỗng nhưng `reverse` ném `NoReverseMatch` → `Http404` | độ dài `version`: 0 (`""`), 1 (`"1"`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-203-BB-01 | version: P1 (không có) | `request.GET = {}`, lớp cha stub `dispatch` trả về `resp` | `view.dispatch(request, event="conf")` | Trả về `resp` từ `super().dispatch` | Đúng như kết quả mong đợi | Pass |
| V2-203-BB-02 | version: P2 (có version, reverse thành công) | `request.GET = {"version": "1.0"}`, `resolver_match.url_name = "schedule"`, `reverse` trả về `"/conf/schedule/v/1.0/"` | `view.dispatch(request, event="conf")` | `HttpResponsePermanentRedirect` (status 301) tới `"/conf/schedule/v/1.0/"` | Đúng như kết quả mong đợi | Pass |
| V2-203-BB-03 | version: P3 (reverse ném `NoReverseMatch`) | `request.GET = {"version": "bad"}`, `reverse` ném `NoReverseMatch` | `view.dispatch(request, event="conf")` | Ném `Http404` | Đúng như kết quả mong đợi | Pass |
