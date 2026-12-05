# Bộ kiểm thử Hộp đen hợp nhất — V2-197 (`CfP.copy_data_from`)

- **File nguồn:** `src/pretalx/submission/models/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_197_CfP_copy_data_from.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `skip_attributes` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số thuộc tính bị bỏ qua: 0, 1, 5, 6.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `other_cfp`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `other_cfp` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: có đủ 6 thuộc tính (headline, text, opening, deadline, settings, fields) | P2: thiếu thuộc tính cần sao chép → AttributeError | Không có biên số – chỉ phân hoạch |
| `skip_attributes` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None hoặc rỗng → sao chép đủ 6 thuộc tính; P2: chứa một phần trong 6 thuộc tính → bỏ qua các thuộc tính đó; P3: chứa đủ 6 thuộc tính → không sao chép thuộc tính nào; P4: chứa tên ngoài danh sách 6 thuộc tính → sao chép đủ 6 thuộc tính | không có | số thuộc tính bị bỏ qua: 0, 1, 5, 6 |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-197-BB-01` | Phân hoạch | other_cfp: P1; skip_attributes: P1 (None) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=None) | Cả 6 thuộc tính của self bằng other_cfp, self.save() được gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-02` | Phân hoạch | other_cfp: P1; skip_attributes: P2 | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['deadline', 'settings']) | deadline và settings giữ nguyên; 4 thuộc tính còn lại bằng other_cfp; gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-03` | Phân hoạch | other_cfp: P1; skip_attributes: P3 | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline','text','opening','deadline','settings','fields']) | Cả 6 thuộc tính của self giữ nguyên; vẫn gọi self.save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-04` | Phân hoạch | other_cfp: P1; skip_attributes: P4 | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['nonexistent']) | Cả 6 thuộc tính của self bằng other_cfp; gọi self.save() 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-05` | Phân hoạch | other_cfp: P2; skip_attributes: P1 | other_cfp thiếu thuộc tính fields | CfP.copy_data_from(self, other_cfp) | Ném AttributeError, không gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-06` | Biên | len(skip_attributes) = 0 (min) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=[]) | Sao chép đủ 6 thuộc tính, gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-07` | Cận biên | len(skip_attributes) = 1 (min+1) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline']) | Giữ nguyên headline, sao chép 5 thuộc tính còn lại, gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-08` | Cận biên | len(skip_attributes) = 5 (max-1) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline','text','opening','deadline','settings']) | Chỉ sao chép fields, 5 thuộc tính còn lại giữ nguyên, gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-197-BB-09` | Biên | len(skip_attributes) = 6 (max) | self và other_cfp có 6 thuộc tính khác nhau | CfP.copy_data_from(self, other_cfp, skip_attributes=['headline','text','opening','deadline','settings','fields']) | Không sao chép thuộc tính nào, vẫn gọi self.save() | Đúng như kết quả mong đợi | **Pass** |
