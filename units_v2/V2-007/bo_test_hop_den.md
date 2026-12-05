# Bộ kiểm thử Hộp đen hợp nhất — V2-007 (`ProfilePictureField.clean`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_007_ProfilePictureField_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `Input [self, value, initial] → file.size (MAX_SIZE=10485760)` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: max-1=10485759, max=10485760, max+1=10485761.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `value (kiểu)`, `Input [self, value, initial] → action`, `required`, `current_picture`, `upload_only`, `Input [self, value, initial] → pk trong select_<pk>`, `Input [self, value, initial] → file (khi upload)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value (kiểu)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: dict | P2: không phải dict (None, str) | Không có biên số – chỉ phân hoạch |
| `Input [self, value, initial] → action` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: 'keep'/vắng; P2: 'remove'; P3: 'select_<pk>'; P4: 'upload' | P5: chuỗi không xác định ('foo'); P6: None | Không có biên số – chỉ phân hoạch |
| `required` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False | - | Không có biên số – chỉ phân hoạch |
| `current_picture` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có; P2: None | - | Không có biên số – chỉ phân hoạch |
| `upload_only` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: False; P2: True | - | Không có biên số – chỉ phân hoạch |
| `Input [self, value, initial] → pk trong select_<pk>` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: số nguyên của ProfilePicture thuộc user | P2: không phải số ('abc',''); P3: pk của user khác/không tồn tại | Không có biên số – chỉ phân hoạch |
| `Input [self, value, initial] → file (khi upload)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có, đuôi ảnh + content_type ảnh, ảnh hợp lệ | P2: None; P3: đuôi/content_type không hợp lệ; P4: ảnh hỏng | Không có biên số – chỉ phân hoạch |
| `Input [self, value, initial] → file.size (MAX_SIZE=10485760)` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: size <= MAX_SIZE | P2: size > MAX_SIZE | max-1=10485759, max=10485760, max+1=10485761 |

## 3. Bảng Test Case Hộp đen hợp nhất (17 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U041-BB-01` | Phân hoạch | value: P1; action: P1; required: P2; current_picture: P2; upload_only: P1 | required=False, current_picture=None, upload_only=False | {'action':'keep'} | trả None | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-02` | Phân hoạch | value: P1; action: P1; required: P1; current_picture: P1 | required=True, current_picture=<pic> | {'action':'keep'} | trả None | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-03` | Phân hoạch | action: P2; required: P2 | required=False | {'action':'remove'} | trả False | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-04` | Phân hoạch | action: P3; pk trong select_<pk>: P1; upload_only: P1 | upload_only=False; user u1 có ProfilePicture pk=7 | {'action':'select_7'} | trả ProfilePicture pk=7 | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-05` | Phân hoạch | action: P3; upload_only: P2 | upload_only=True | {'action':'select_7'} | ValidationError 'Invalid picture selection.' code='invalid' | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-06` | Phân hoạch | action: P4; file: P1; file.size: P1 | required=False | {'action':'upload','file':SimpleUploadedFile('a.png', <png hợp lệ>, 'image/png')} (size ~1KB) | trả về chính file đó | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-07` | Phân hoạch | value: P2 | - | value=None | trả None | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-08` | Phân hoạch | action: P5 | - | {'action':'foo'} | kỳ vọng ValidationError invalid; thực tế trả None (coi như keep) [NGHI LỖI: action không hợp lệ bị bỏ qua im lặng, bỏ qua cả kiểm tra required] | XFAIL (NGHI LỖI: action không hợp lệ bị bỏ qua im lặng (trả None)) | **XFAIL** |
| `U041-BB-09` | Phân hoạch | action: P6 | - | {'action':None} | kỳ vọng ValidationError/None; thực tế AttributeError ('NoneType' has no attribute 'startswith') [NGHI LỖI] | XFAIL (NGHI LỖI: action=None gây AttributeError thay vì ValidationError/None) | **XFAIL** |
| `U041-BB-10` | Phân hoạch | pk trong select_<pk>: P2 | upload_only=False | {'action':'select_abc'} | ValidationError 'Invalid picture selection.' code='invalid' | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-11` | Phân hoạch | pk trong select_<pk>: P3 | upload_only=False; pk=8 thuộc user khác | {'action':'select_8'} | ValidationError 'Invalid picture selection.' code='invalid' | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-12` | Phân hoạch | file: P2 | - | {'action':'upload','file':None} | ValidationError 'No file was uploaded.' code='required' | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-13` | Phân hoạch | file: P3 | - | upload file 'a.png' content_type='application/pdf' | ValidationError 'Please upload an image file (JPG, PNG, GIF, or WebP).' code='invalid' | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-14` | Phân hoạch | file: P4 | - | upload 'a.png', image/png, nội dung b'xx' | ValidationError 'Upload a valid image. ...' (từ validate_image) | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-15` | Biên | size: max | size=10485760 | {'action':'upload','file':f} | trả f | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-16` | Cận biên | size: max-1 | file png hợp lệ, size mock=10485759 | {'action':'upload','file':f} | trả f | Đúng như kết quả mong đợi | **Pass** |
| `U041-BB-17` | Cận biên | file.size: P2 – max+1=10485761 | size=10485761 | {'action':'upload','file':f} | ValidationError 'Please do not upload files larger than 10 MB!' code='invalid' [NGHI LỖI: chuỗi '10 MB' cố định, sai nếu cấu hình files.upload_limit khác 10] | Đúng như kết quả mong đợi | **Pass** |
