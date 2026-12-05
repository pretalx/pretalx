# Bộ kiểm thử Hộp đen hợp nhất — V2-259 (`JSONSerializer.render`)

- **File nguồn:** `src/pretalx/common/tables/export.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_259_JSONSerializer_render.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `table (export_column_names(), as_values())` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: số dòng dữ liệu sau tiêu đề: 0 (biên dưới), 1 (cận biên dưới), 2.
  - ``table` (`export_column_names()`, `as_values()`)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số dòng dữ liệu sau tiêu đề: 0 (biên dưới), 1 (cận biên dưới), 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `file`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `table (export_column_names(), as_values())` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chỉ có dòng tiêu đề (0 dòng dữ liệu) → "[]"; P2: có 1 dòng dữ liệu khớp số cột → mảng JSON 1 phần tử; P3: có nhiều dòng dữ liệu (≥2) khớp số cột → mảng JSON ngăn cách ,\n | P4: số phần tử trong dòng không khớp len(names) → ValueError; P5: as_values() rỗng hoàn toàn (không có dòng tiêu đề) → StopIteration | số dòng dữ liệu sau tiêu đề: 0 (biên dưới), 1 (cận biên dưới), 2 |
| `file` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: luồng binary hợp lệ (io.BytesIO) | không kiểm thử lỗi OS I/O | Không có biên số – chỉ phân hoạch |
| ``table` (`export_column_names()`, `as_values()`)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | số dòng dữ liệu sau tiêu đề: 0 (biên dưới), 1 (cận biên dưới), 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-259-BB-01` | Phân hoạch | table: P1; file: P1 | serializer = JSONSerializer() | names=["id", "name"], rows=iter([["ID", "Name"]]), file=BytesIO() | Nội dung ghi vào file là "[]" | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-02` | Phân hoạch | table: P2; file: P1 | serializer = JSONSerializer() | names=["id", "name"], rows=iter([["ID", "Name"], [1, "Alice"]]), file=BytesIO() | JSON hợp lệ [{"id": 1, "name": "Alice"}], kết thúc bằng "\n]" | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-03` | Phân hoạch | table: P3; file: P1 | serializer = JSONSerializer() | names=["id", "name"], rows=iter([["ID", "Name"], [1, "A"], [2, "B"]]), file=BytesIO() | JSON hợp lệ [{"id": 1, "name": "A"}, {"id": 2, "name": "B"}], các phần tử ngăn cách bằng ,\n | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-04` | Phân hoạch | table: P4 | serializer = JSONSerializer() | names=["id", "name"], rows=iter([["ID", "Name"], [1]]), file=BytesIO() | Ném ValueError | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-05` | Phân hoạch | table: P5 | serializer = JSONSerializer() | names=["id"], rows=iter([]), file=BytesIO() | Ném StopIteration | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-06` | Biên | số dòng dữ liệu = 0 (biên dưới vòng lặp) | serializer = JSONSerializer() | names=["k"], rows=iter([["K"]]), file=BytesIO() | Nội dung ghi chính xác là "[]" | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-07` | Cận biên | số dòng dữ liệu = 1 (cận biên dưới) | serializer = JSONSerializer() | names=["k"], rows=iter([["K"], ["v1"]]), file=BytesIO() | JSON parse ra [{"k": "v1"}], không chứa "},\n" | Đúng như kết quả mong đợi | **Pass** |
| `V2-259-BB-08` | Cận biên | số dòng dữ liệu = 2 (chuyển trạng thái empty=False) | serializer = JSONSerializer() | names=["k"], rows=iter([["K"], ["v1"], ["v2"]]), file=BytesIO() | JSON parse ra [{"k": "v1"}, {"k": "v2"}], chứa "},\n" | Đúng như kết quả mong đợi | **Pass** |
