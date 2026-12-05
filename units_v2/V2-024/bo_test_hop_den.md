# Bộ kiểm thử Hộp đen hợp nhất — V2-024 (`CfPEditorField.post`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_024_CfPEditorField_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.POST (hợp lệ của CfPFieldConfigForm)`, `self.field_key so với request.event.cfp.fields`, `Tập trường tùy chọn trong form.fields`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.POST (hợp lệ của CfPFieldConfigForm)` | int (ε = 1) | giá trị nguyên giữa miền hợp lệ | P1: form hợp lệ (is_valid() == True) | P2: form không hợp lệ (is_valid() == False) → render lại modal lỗi | không có biên số |
| `self.field_key so với request.event.cfp.fields` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: đã tồn tại trong cfp.fields; P2: chưa tồn tại trong cfp.fields (lấy mặc định từ default_fields()) | — | không có biên số |
| `Tập trường tùy chọn trong form.fields` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: không có trường giới hạn nào; P2: có các trường độ dài (min_length, max_length); P3: có max; P4: có các trường số (min_number, max_number) | — | không có biên số |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-024-BB-01` | Phân hoạch | request.POST: P2 | cfp.fields = {} | Form không hợp lệ (is_valid=False) | Render orga/cfp/editor.html#field-modal, không gọi cfp.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-02` | Phân hoạch | request.POST: P1; field_key: P1; form.fields: P1 | cfp.fields = {'title': {'visibility': 'optional'}} | Form hợp lệ chỉ có visibility='required', không có trường giới hạn | Cập nhật visibility, gọi cfp.save() & flow.update_field_config(...), render #step-content-inner với HX-Trigger='closeModal' | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-03` | Phân hoạch | request.POST: P1; field_key: P2; form.fields: P2 | cfp.fields = {}, default_fields() có 'abstract' | Form hợp lệ có min_length=10, max_length=500 | Khởi tạo từ default_fields(), lưu min_length=10, max_length=500, trả response HX-Trigger='closeModal' | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-04` | Phân hoạch | request.POST: P1; field_key: P1; form.fields: P3 | cfp.fields = {'tags': {}} | Form hợp lệ có max=5 | Lưu cfp.fields['tags']['max'] = 5, gọi cfp.save() | Đúng như kết quả mong đợi | **Pass** |
| `V2-024-BB-05` | Phân hoạch | request.POST: P1; field_key: P1; form.fields: P4 | cfp.fields = {'duration': {}} | Form hợp lệ có min_number=15, max_number=60 | Lưu cfp.fields['duration']['min'] = 15, cfp.fields['duration']['max'] = 60, gọi cfp.save() | Đúng như kết quả mong đợi | **Pass** |
