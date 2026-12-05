# Bộ kiểm thử Hộp đen hợp nhất — V2-255 (`ColourColumn.render`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_255_ColourColumn_render.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `value`, `record`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: có thuộc tính .color (dùng value.color và str(value)); P2: không có thuộc tính .color (VD str, dùng record.color và value) | không có | không có biên số – chỉ phân hoạch |
| `record` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng có thuộc tính .color | P2: đối tượng không có .color (khi value không có .color → AttributeError) | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-255-BB-01` | Phân hoạch | value: P1; record: P1 | stub color_dot; value có .color="#ff0000" và __str__() -> "Python" | col.render(value, record) | Gọi color_dot(color="#ff0000", label="Python") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-255-BB-02` | Phân hoạch | value: P2; record: P1 | stub color_dot; value="Backend", record.color="#00ff00" | col.render("Backend", record) | Gọi color_dot(color="#00ff00", label="Backend") và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-255-BB-03` | Phân hoạch | value: P2; record: P2 | stub color_dot; value="Backend", record=object() không có .color | col.render("Backend", object()) | Phát sinh AttributeError | Đúng như kết quả mong đợi | **Pass** |
