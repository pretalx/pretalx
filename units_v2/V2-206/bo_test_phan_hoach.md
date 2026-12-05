# V2-206 · `SpeakerList.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/speaker.py` (dòng 39–54)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_206_SpeakerList_get_queryset.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.request.GET.get("q")``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.request.GET.get("q")``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.GET.get("q")` | P1: không có hoặc rỗng (`None`/`""`) → không lọc thêm; P2: chuỗi khác rỗng (vd `"alice"`) → lọc `effective_name__icontains=query` | không có | độ dài `q`: 0 (`""`), 1 (`"a"`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-206-BB-01 | q: P1 (không có) | `self.request.GET = {}`, stub `speakers_for_event` & `talks_for_event` | `SpeakerList.get_queryset(view)` | Trả về queryset đã `order_by` + `prefetch_related`, KHÔNG gọi `.filter` | Đúng như kết quả mong đợi | Pass |
| V2-206-BB-02 | q: P2 (chuỗi khác rỗng) | `self.request.GET = {"q": "alice"}`, stub `speakers_for_event` & `talks_for_event` | `SpeakerList.get_queryset(view)` | Gọi `.filter(effective_name__icontains="alice")` và trả về queryset đã lọc | Đúng như kết quả mong đợi | Pass |
