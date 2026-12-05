# V2-025 · `TableExportViewData.get` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 162–190)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_025_TableExportViewData_get.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``filterset` & `table_filter``, ``table_export.ordering``, `Quyền xuất (`can_export`)`, ``list_url` (`table_class.get_list_url`)`, ``query` sau tổng hợp`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``filterset` & `table_filter``, ``table_export.ordering``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Quyền xuất (`can_export`) | P1: `True` | P2: `False` → `Http404` | không có biên số (bool) |
| `list_url` (`table_class.get_list_url`) | P1: chuỗi URL hợp lệ (vd. `"/orga/list/"`) | P2: `None` / `""` → `Http404` | không có biên số |
| `filterset` & `table_filter` | P1: `filterset` là `None`; P2: `filterset` có filter có `initial != None` và chưa có trong `query` (gán `EMPTY_VALUE`); P3: `filterset` có filter không thỏa điều kiện | — | số filter trong `filterset.filters`: `0`, `1` |
| `table_export.ordering` | P1: rỗng / `None`; P2: không rỗng (vd. `["title"]`) | — | số phần tử `len(ordering)`: `0`, `1` |
| `query` sau tổng hợp | P1: rỗng → redirect `list_url`; P2: có tham số → redirect `list_url?query` | — | không có biên số |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-025-BB-01 | `can_export`: P2 | `can_export` trả về `False` | `get(request)` | Raise `Http404` | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-02 | `can_export`: P1; `list_url`: P2 | `get_list_url` trả về `""` | `get(request)` | Raise `Http404` | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-03 | `can_export`: P1; `list_url`: P1; `filterset`: P1; `ordering`: P1; `query`: P1 | `filters={}`, `filterset=None`, `ordering=[]` | `get(request)` | Redirect tới `"/orga/list/"` (không có `?`) | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-04 | `filterset`: P2; `ordering`: P1; `query`: P2 | `filters={}`, `filterset` có filter `param="state"`, `get_initial()="accepted"` | `get(request)` | Redirect tới `"/orga/list/?state=<EMPTY_VALUE>"` | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-05 | `filterset`: P3; `ordering`: P2; `query`: P2 | `filters={"state": "submitted"}`, `ordering=["title", "-code"]`, `prefix="p-"`, `order_by_field="sort"` | `get(request)` | Redirect tới `"/orga/list/?..."` chứa `state=submitted` và `p-sort=title&p-sort=-code` | Đúng như kết quả mong đợi | Pass |
