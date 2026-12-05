# V2-208 · `is_public_and_versioned` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/widget.py` (dòng 55–62)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_208_is_public_and_versioned.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``version``, ``request.GET["v"]``, ``request.event` (trạng thái `is_widget_visible`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `version` | P1: `"wip"` (→ `False`); P2: chuỗi khác rỗng != `"wip"` (VD `"v1"`); P3: `None` hoặc `""` (fallback sang `request.GET.get("v")`) | không có | không có biên số – chỉ phân hoạch |
| `request.GET["v"]` | P1: `"wip"` (→ `False` khi `version` falsy); P2: giá trị khác hoặc không có khóa `"v"` | không có | không có biên số – chỉ phân hoạch |
| `request.event` (trạng thái `is_widget_visible`) | P1: widget hiển thị công khai (`True`); P2: widget không hiển thị (`False`) | không có | không có biên số (kiểu bool) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-208-BB-01 | version: P1 | stub `is_widget_visible` trả về `True` | `is_public_and_versioned(req(GET={}), event, version="wip")` | Trả về `False`, không gọi `is_widget_visible` | Đúng như kết quả mong đợi | Pass |
| V2-208-BB-02 | version: P3; request.GET["v"]: P1 | stub `is_widget_visible` trả về `True` | `is_public_and_versioned(req(GET={"v": "wip"}), event, version=None)` | Trả về `False`, không gọi `is_widget_visible` | Đúng như kết quả mong đợi | Pass |
| V2-208-BB-03 | version: P2; request.event: P1 | stub `is_widget_visible` trả về `True` | `is_public_and_versioned(req(GET={"v": "wip"}), event, version="v1")` | `version` ưu tiên hơn `GET["v"]`; gọi `is_widget_visible(None, req.event)` và trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-208-BB-04 | version: P3; request.GET["v"]: P2; request.event: P2 | stub `is_widget_visible` trả về `False` | `is_public_and_versioned(req(GET={}), event, version="")` | Gọi `is_widget_visible(None, req.event)` và trả về `False` | Đúng như kết quả mong đợi | Pass |
