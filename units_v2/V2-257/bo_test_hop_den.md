# Bộ kiểm thử Hộp đen hợp nhất — V2-257 (`TemplateColumn.value`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_257_TemplateColumn_value.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.placeholder`, `Giá trị từ super().value(**kwargs)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.placeholder` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: chuỗi không rỗng (VD "—"); P2: None | không có | không có biên số – chỉ phân hoạch |
| `Giá trị từ super().value(**kwargs)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: bằng self.placeholder (→ trả về ""); P2: khác self.placeholder (→ trả về nguyên result) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-257-BB-01` | Phân hoạch | placeholder: P1; super().value: P1 | stub tables.TemplateColumn.value trả về "—"; self.placeholder = "—" | col.value(record=rec) | Trả về "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-257-BB-02` | Phân hoạch | placeholder: P1; super().value: P2 | stub tables.TemplateColumn.value trả về "Hello"; self.placeholder = "—" | col.value(record=rec) | Trả về "Hello" | Đúng như kết quả mong đợi | **Pass** |
| `V2-257-BB-03` | Phân hoạch | placeholder: P2; super().value: P2 | stub tables.TemplateColumn.value trả về "Hello"; self.placeholder = None | col.value(record=rec) | Trả về "Hello" | Đúng như kết quả mong đợi | **Pass** |
| `V2-257-BB-04` | Phân hoạch | placeholder: P2; super().value: P1 | stub tables.TemplateColumn.value trả về None; self.placeholder = None | col.value(record=rec) | Trả về "" (do None == None) | Đúng như kết quả mong đợi | **Pass** |
