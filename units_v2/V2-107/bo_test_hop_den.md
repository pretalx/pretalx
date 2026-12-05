# Bộ kiểm thử Hộp đen hợp nhất — V2-107 (`copy_table_exports`)

- **File nguồn:** `src/pretalx/common/receivers.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_107_copy_table_exports.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `Danh sách TableExport của source` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: số TableExport: 0 (biên), 1, 2 (cận biên).
  - `Danh sách `TableExport` của `source`` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số `TableExport`: 0 (biên), 1, 2 (cận biên).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `other (slug sự kiện nguồn)`, ``other` (slug sự kiện nguồn)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `other (slug sự kiện nguồn)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: không khớp Event nào (source is None); P2: khớp 1 Event (không phân biệt hoa thường) | — | không có biên |
| `Danh sách TableExport của source` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: rỗng []; P2: có bản ghi với columns/ordering/filters đầy đủ; P3: có bản ghi với columns/ordering/filters là None | — | số TableExport: 0 (biên), 1, 2 (cận biên) |
| `Danh sách `TableExport` của `source`` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số `TableExport`: 0 (biên), 1, 2 (cận biên) |
| ``other` (slug sự kiện nguồn)` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-107-BB-01` | Phân hoạch | other: P1 (source is None) | Event.objects.filter(...).first() trả về None | copy_table_exports(sender=target, other='missing', ...) | Trả về None; không truy vấn TableExport và không gọi _option_map | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BB-02` | Phân hoạch | other: P2; exports: P1 ([]) | source tồn tại; TableExport.objects.filter(event=source) trả về [] | copy_table_exports(sender=target, other='SRC', ...) | Trả về None; không gọi _option_map và không lưu bản ghi nào | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BB-03` | Phân hoạch | other: P2; exports: P2 (dữ liệu đầy đủ) | 1 TableExport với pk=5, columns=['q_1'], ordering=['-q_1'], filters={'track': [1]} | copy_table_exports(sender=target, other='src', ...) | export.pk is None, export.event is target, columns/ordering/filters được remap đúng và gọi export.save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BB-04` | Phân hoạch | other: P2; exports: P3 (None fields) | 1 TableExport có columns=None, ordering=None, filters=None | copy_table_exports(sender=target, other='src', ...) | Truyền [] cho remap_columns và {} cho remap_filters; export.save() được gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BVA-01` | Biên | len(exports) = 0 | source tồn tại; exports = [] | copy_table_exports(sender=target, other='src', ...) | Thoát sớm; save() gọi 0 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BVA-02` | Cận biên | len(exports) = 1 | source tồn tại; exports = [exp1] | copy_table_exports(sender=target, other='src', ...) | Vòng lặp 1 lần; exp1.pk is None, exp1.event is target, exp1.save() gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-107-BVA-03` | Cận biên | len(exports) = 2 | source tồn tại; exports = [exp1, exp2] | copy_table_exports(sender=target, other='src', ...) | Vòng lặp 2 lần; cả exp1 và exp2 đều có pk=None, event=target và được save() | Đúng như kết quả mong đợi | **Pass** |
