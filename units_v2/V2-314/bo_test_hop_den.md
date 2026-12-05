# Bộ kiểm thử Hộp đen hợp nhất — V2-314 (`OutboxMailTable.value_template_role`)

- **File nguồn:** `src/pretalx/orga/tables/mail.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_314_OutboxMailTable_value_template_role.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `record.template.role` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `len(role)`: 0 (`""`), 1 (`"a"`).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `record.template`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `record.template` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None → trả về None; P2: đối tượng template khác None → kiểm tra role | không có | Không có biên số – chỉ phân hoạch |
| `record.template.role` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None / "" (falsy) → trả về None; P2: chuỗi role khác rỗng → trả về record.template.role | không có | độ dài `len(role)`: 0 (`""`), 1 (`"a"`) |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-314-BB-01` | Phân hoạch | record.template: P2; role: P2 | record.template = SimpleNamespace(role="new_submission") | value_template_role(record) | Trả về "new_submission" | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-02` | Phân hoạch | record.template: P2; role: P1 (None) | record.template = SimpleNamespace(role=None) | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-03` | Phân hoạch | record.template: P2; role: P1 ("") | record.template = SimpleNamespace(role="") | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-04` | Phân hoạch | record.template: P1 (None) | record.template = None | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-05` | Biên | len(record.template.role) = 0 ("", P1) | record.template = SimpleNamespace(role="") | value_template_role(record) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-314-BB-06` | Cận biên | len(record.template.role) = 1 ("a", 0 + 1, P2) | record.template = SimpleNamespace(role="a") | value_template_role(record) | Trả về "a" | Đúng như kết quả mong đợi | **Pass** |
