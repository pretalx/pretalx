# Bộ kiểm thử Hộp đen hợp nhất — V2-075 (`GenerateCode.save`)

- **File nguồn:** `src/pretalx/common/models/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_075_GenerateCode_save.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `kwargs["update_fields"]` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `update_fields`: 0 (`[]`), 1 (`["name"]`).
  - `Số lần IntegrityError liên tiếp khi super().save()` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: 0, 1, 2 (biên thành công tối đa), 3 (cận biên vượt ngưỡng).
  - `Số lần `IntegrityError` liên tiếp khi `super().save()`` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1, 2 (biên thành công tối đa), 3 (cận biên vượt ngưỡng).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `getattr(self, self.code_property, None)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `getattr(self, self.code_property, None)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đã có mã (truthy, vd "EXIST1") → lưu trực tiếp; P2: chưa có mã (None hoặc "") → sinh mã với retry | không có | Không có biên số – chỉ phân hoạch |
| `kwargs["update_fields"]` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không truyền "update_fields"; P2: truyền "update_fields" (vd ["name"]) → hợp nhất thêm self.code_property | không có | độ dài `update_fields`: 0 (`[]`), 1 (`["name"]`) |
| `Số lần IntegrityError liên tiếp khi super().save()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 0 lần (thành công ngay lần 1); P2: 1–2 lần (reset mã thành None và thử lại thành công) | P3: >= 3 lần (lần 3 attempt == 2 vẫn lỗi → ném lại IntegrityError) | 0, 1, 2 (biên thành công tối đa), 3 (cận biên vượt ngưỡng) |
| `Số lần `IntegrityError` liên tiếp khi `super().save()`` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | 0, 1, 2 (biên thành công tối đa), 3 (cận biên vượt ngưỡng) |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-075-BB-01` | Phân hoạch | code: P1; update_fields: P1; IntegrityError: P1 | Đối tượng GenerateCode có code="EXIST1", code_property="code" | obj.save(force_insert=True) | Gọi thẳng super().save(force_insert=True), không gọi assign_code(), giữ nguyên code="EXIST1" | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-02` | Phân hoạch | code: P2; update_fields: P1; IntegrityError: P1 | Đối tượng có code=None, super().save() thành công lần đầu | obj.save() | Gọi assign_code() 1 lần, gọi super().save() trong transaction.atomic() và trả về kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-03` | Phân hoạch | code: P2; update_fields: P2; IntegrityError: P1 | Đối tượng có code=None, super().save() thành công lần đầu | obj.save(update_fields=["title"]) | kwargs["update_fields"] trở thành {"code", "title"}, gọi assign_code() 1 lần và lưu thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-04` | Phân hoạch | code: P2; update_fields: P1; IntegrityError: P2 | Đối tượng có code=None, super().save() ném IntegrityError 1 lần rồi thành công | obj.save() | Lần 1 reset code=None, lần 2 gọi assign_code() lại và trả về kết quả thành công | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-05` | Phân hoạch | code: P2; update_fields: P1; IntegrityError: P3 | Đối tượng có code=None, super().save() ném IntegrityError cả 3 lần | obj.save() | Gọi assign_code() 3 lần và ném lại IntegrityError ở lần thử thứ 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-06` | Biên | Số lần IntegrityError = 0 (min, P1) | code=None, super().save() thành công ngay lần 1 | obj.save() | Thành công ở lần thử đầu tiên (assign_code gọi 1 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-07` | Cận biên | Số lần IntegrityError = 1 (min+1, P2) | code=None, super().save() lỗi 1 lần rồi thành công | obj.save() | Thành công ở lần thử thứ 2 (assign_code gọi 2 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-08` | Biên | Số lần IntegrityError = 2 (max thành công, P2) | code=None, super().save() lỗi 2 lần rồi thành công ở lần 3 (attempt == 2) | obj.save() | Thành công ở lần thử thứ 3 (assign_code gọi 3 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-09` | Cận biên | Số lần IntegrityError = 3 (max+1, P3) | code=None, super().save() lỗi cả 3 lần | obj.save() | Ném IntegrityError ở lần thử thứ 3 (assign_code gọi 3 lần) | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-10` | Biên | len(update_fields) = 0 (min, P2) | code=None, super().save() thành công | obj.save(update_fields=[]) | kwargs["update_fields"] == {"code"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-075-BB-11` | Cận biên | len(update_fields) = 1 (min+1, P2) | code=None, super().save() thành công | obj.save(update_fields=["name"]) | kwargs["update_fields"] == {"code", "name"} | Đúng như kết quả mong đợi | **Pass** |
