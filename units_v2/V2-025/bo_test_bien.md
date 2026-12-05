# V2-025 · `TableExportViewData.get` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 162–190)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_025_TableExportViewData_get.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``filterset` & `table_filter``, ``table_export.ordering``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `Quyền xuất (`can_export`)`, ``list_url` (`table_class.get_list_url`)`, ``query` sau tổng hợp`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``filterset` & `table_filter`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số filter trong `filterset.filters`: `0`, `1` | Xét biên mạnh (OFAT) |
| ``table_export.ordering`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử `len(ordering)`: `0`, `1` | Xét biên mạnh (OFAT) |
| `Quyền xuất (`can_export`)` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``list_url` (`table_class.get_list_url`)` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``query` sau tổng hợp` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-025-BB-06 | Biên | `len(filterset.filters) = 0` (min) | `filters={}`, `filterset.filters={}`, `ordering=[]` | `get(request)` | Redirect `"/orga/list/"` (không có query) | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-07 | Cận biên | `len(filterset.filters) = 1` (min+1) | `filters={}`, 1 filter có `initial="x"`, `ordering=[]` | `get(request)` | Redirect `"/orga/list/?f=<EMPTY_VALUE>"` | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-08 | Biên | `len(table_export.ordering) = 0` (min) | `filters={}`, `filterset=None`, `ordering=[]` | `get(request)` | Redirect `"/orga/list/"` | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-09 | Cận biên | `len(table_export.ordering) = 1` (min+1) | `filters={}`, `filterset=None`, `ordering=["title"]` | `get(request)` | Redirect `"/orga/list/?sort=title"` | Đúng như kết quả mong đợi | Pass |
