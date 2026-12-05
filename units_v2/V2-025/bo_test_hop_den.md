# Bộ kiểm thử Hộp đen hợp nhất — V2-025 (`TableExportViewData.get`)

- **File nguồn:** `src/pretalx/orga/views/exports.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_025_TableExportViewData_get.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `filterset & table_filter` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: số filter trong filterset.filters: 0, 1.
  - `table_export.ordering` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử `len(ordering)`: `0`, `1`.
  - ``filterset` & `table_filter`` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số filter trong `filterset.filters`: `0`, `1`.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Quyền xuất (can_export)`, `list_url (table_class.get_list_url)`, `query sau tổng hợp`, `Quyền xuất (`can_export`)`, ``list_url` (`table_class.get_list_url`)`, ``query` sau tổng hợp`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Quyền xuất (can_export)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True | P2: False → Http404 | không có biên số (bool) |
| `list_url (table_class.get_list_url)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi URL hợp lệ (vd. '/orga/list/') | P2: None / '' → Http404 | không có biên số |
| `filterset & table_filter` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: filterset là None; P2: filterset có filter có initial != None và chưa có trong query (gán EMPTY_VALUE); P3: filterset có filter không thỏa điều kiện | — | số filter trong filterset.filters: 0, 1 |
| `table_export.ordering` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng / None; P2: không rỗng (vd. ['title']) | — | số phần tử `len(ordering)`: `0`, `1` |
| `query sau tổng hợp` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: rỗng → redirect list_url; P2: có tham số → redirect list_url?query | — | không có biên số |
| ``filterset` & `table_filter`` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số filter trong `filterset.filters`: `0`, `1` |
| `Quyền xuất (`can_export`)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |
| ``list_url` (`table_class.get_list_url`)` | str / độ dài (int) | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |
| ``query` sau tổng hợp` | int / số lượng phần tử | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-025-BB-01` | Phân hoạch | can_export: P2 | can_export trả về False | get(request) | Raise Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-02` | Phân hoạch | can_export: P1; list_url: P2 | get_list_url trả về '' | get(request) | Raise Http404 | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-03` | Phân hoạch | can_export: P1; list_url: P1; filterset: P1; ordering: P1; query: P1 | filters={}, filterset=None, ordering=[] | get(request) | Redirect tới '/orga/list/' (không có '?') | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-04` | Phân hoạch | filterset: P2; ordering: P1; query: P2 | filters={}, filterset có filter param='state', get_initial()='accepted' | get(request) | Redirect tới '/orga/list/?state=<EMPTY_VALUE>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-05` | Phân hoạch | filterset: P3; ordering: P2; query: P2 | filters={'state': 'submitted'}, ordering=['title', '-code'], prefix='p-', order_by_field='sort' | get(request) | Redirect tới '/orga/list/?...' chứa state=submitted và p-sort=title&p-sort=-code | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-06` | Biên | len(filterset.filters) = 0 (min) | filters={}, filterset.filters={}, ordering=[] | get(request) | Redirect '/orga/list/' (không có query) | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-07` | Cận biên | len(filterset.filters) = 1 (min+1) | filters={}, 1 filter có initial='x', ordering=[] | get(request) | Redirect '/orga/list/?f=<EMPTY_VALUE>' | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-08` | Biên | len(table_export.ordering) = 0 (min) | filters={}, filterset=None, ordering=[] | get(request) | Redirect '/orga/list/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-025-BB-09` | Cận biên | len(table_export.ordering) = 1 (min+1) | filters={}, filterset=None, ordering=['title'] | get(request) | Redirect '/orga/list/?sort=title' | Đúng như kết quả mong đợi | **Pass** |
