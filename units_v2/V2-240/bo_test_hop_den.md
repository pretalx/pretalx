# Bộ kiểm thử Hộp đen hợp nhất — V2-240 (`ProfilePictureField.has_changed`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_240_ProfilePictureField_has_changed.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `data`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `data` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: không phải dict (None, str, list) → False; P2: dict có action == 'keep' → False; P3: dict không có khóa 'action' (mặc định 'keep') → False; P4: dict có action != 'keep' (vd. 'upload', 'delete') → True | không có | không có biên số – chỉ phân hoạch kiểu và giá trị khóa 'action' |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-240-BB-01` | Phân hoạch | data: P1 (None) | field = ProfilePictureField() | field.has_changed('old.png', None) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-02` | Phân hoạch | data: P1 (str) | field = ProfilePictureField() | field.has_changed('old.png', 'upload') | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-03` | Phân hoạch | data: P2 (action='keep') | field = ProfilePictureField() | field.has_changed('old.png', {'action': 'keep'}) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-04` | Phân hoạch | data: P3 (thiếu khóa 'action') | field = ProfilePictureField() | field.has_changed('old.png', {}) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-05` | Phân hoạch | data: P4 (action='upload') | field = ProfilePictureField() | field.has_changed('old.png', {'action': 'upload'}) | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-240-BB-06` | Phân hoạch | data: P4 (action='delete') | field = ProfilePictureField() | field.has_changed('old.png', {'action': 'delete'}) | True | Đúng như kết quả mong đợi | **Pass** |
