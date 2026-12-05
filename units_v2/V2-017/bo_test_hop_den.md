# Bộ kiểm thử Hộp đen hợp nhất — V2-017 (`HierarkeyMixin.save`)

- **File nguồn:** `src/pretalx/common/forms/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_017_HierarkeyMixin_save.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Input [self] → value = cleaned_data[name]`, `file cũ trong settings`, `default_storage.delete`, `Input [self] → field có trong self.fields`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Input [self] → value = cleaned_data[name]` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: UploadedFile mới; P2: File không đổi; P3: rỗng (None/False) với FileField; P4: None với field thường; P5: giá trị khác hiện tại; P6: giá trị bằng hiện tại | - | không có biên số – chỉ phân hoạch |
| `file cũ trong settings` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |
| `default_storage.delete` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: thành công | P2: raise OSError | không có biên số – chỉ phân hoạch |
| `Input [self] → field có trong self.fields` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có; P2: không (field None) | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U070-BB-01` | Phân hoạch | value = cleaned_data[name]: P1; file cũ trong settings: P1; default_storage.delete: P1; field có trong self.fields: P1 | event.settings.logo='old.png' tồn tại; Meta.hierarkey_fields=['logo'] | cleaned_data={'logo':SimpleUploadedFile('n.png',...)} | default_storage.delete('old.png') được gọi; file mới được lưu với tên từ get_new_filename; settings.logo trỏ tới file mới | Đúng như kết quả mong đợi | **Pass** |
| `U070-BB-02` | Phân hoạch | value = cleaned_data[name]: P1; file cũ trong settings: P2 | settings.logo chưa có | như trên | không gọi delete; settings.logo được set | Đúng như kết quả mong đợi | **Pass** |
| `U070-BB-03` | Phân hoạch | value = cleaned_data[name]: P2 | settings.logo='a.png' | cleaned_data={'logo':File(a.png)} | không đổi settings, không xoá | Đúng như kết quả mong đợi | **Pass** |
| `U070-BB-04` | Phân hoạch | value = cleaned_data[name]: P3; file cũ trong settings: P1 | field FileField, settings.logo='a.png' | cleaned_data={'logo':False} | default_storage.delete('a.png'); del settings['logo'] | Đúng như kết quả mong đợi | **Pass** |
| `U070-BB-05` | Phân hoạch | value = cleaned_data[name]: P4; field có trong self.fields: P2 | hierarkey_fields có 'y' không nằm trong form.fields | cleaned_data={'y':None} | self.fields.get('y') là None nên không vào nhánh FileField; value None -> del settings['y'] (về mặc định) | Đúng như kết quả mong đợi | **Pass** |
| `U070-BB-06` | Phân hoạch | value = cleaned_data[name]: P5 | settings.x='abc' | cleaned_data={'x':'xyz'} | settings.set('x','xyz') | Đúng như kết quả mong đợi | **Pass** |
| `U070-BB-07` | Phân hoạch | value = cleaned_data[name]: P6 | settings.x='abc' | cleaned_data={'x':'abc'} | không gọi settings.set | Đúng như kết quả mong đợi | **Pass** |
| `U070-BB-08` | Phân hoạch | default_storage.delete: P2 | event.settings.logo='old.png' tồn tại; default_storage.delete raise OSError | UploadedFile mới | logger.exception('Deleting file %s failed.') ; vẫn lưu file mới | Đúng như kết quả mong đợi | **Pass** |
