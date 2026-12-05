# Bộ kiểm thử Hộp đen hợp nhất — V2-320 (`TableExportTable.count_filters`)

- **File nguồn:** `src/pretalx/orga/tables/table_export.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_320_TableExportTable_count_filters.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `record.filters` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `len(record.filters)`: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `record.table_class`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `record.filters` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None hoặc {} → trả về 0; P2: khác rỗng, mọi giá trị sau _as_values khớp defaults.get(param) → trả về 0; P3: khác rỗng, có ít nhất 1 phần tử khác defaults.get(param) (hoặc param không có trong defaults) → trả về số phần tử khác mặc định | không có phân hoạch không hợp lệ | độ dài `len(record.filters)`: 0, 1, 2 |
| `record.table_class` | int / miền có thứ tự | Norm (mặc định hợp lệ) | P1: lớp bảng hợp lệ (hoặc None) truyền vào self.get_filter_defaults | không có phân hoạch không hợp lệ | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-320-BB-01` | Phân hoạch | record.filters: P1 (None) | record = SimpleNamespace(filters=None | table_class=FakeTable) | TableExportTable.count_filters(self_gia, record) | 0, không gọi get_filter_defaults | **Đúng như kết quả mong đợi** |
| `V2-320-BB-02` | Phân hoạch | record.filters: P2 | defaults = {'state': ['submitted']}; record.filters = {'state': ['submitted']} | TableExportTable.count_filters(self_gia, record) | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-03` | Phân hoạch | record.filters: P3 | defaults = {'state': ['submitted']}; record.filters = {'state': ['accepted'], 'track': '1'} | TableExportTable.count_filters(self_gia, record) | 2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-04` | Phân hoạch | record.filters: P3 (hỗn hợp trùng và khác mặc định) | defaults = {'state': ['submitted'], 'q': ['abc']}; record.filters = {'state': 'submitted', 'q': 'xyz'} | TableExportTable.count_filters(self_gia, record) | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-05` | Biên | len(record.filters) = 0 ({}) | record.filters = {} | TableExportTable.count_filters(self_gia, record) | 0, không gọi get_filter_defaults | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-06` | Cận biên | len(record.filters) = 1 (min+1, 1 filter khác mặc định) | defaults = {}; record.filters = {'state': 'accepted'} | TableExportTable.count_filters(self_gia, record) | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-320-BB-07` | Cận biên | len(record.filters) = 2 (2 filter khác mặc định) | defaults = {}; record.filters = {'state': 'accepted', 'track': '2'} | TableExportTable.count_filters(self_gia, record) | 2 | Đúng như kết quả mong đợi | **Pass** |
