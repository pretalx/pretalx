# U041 · `ProfilePictureField.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 291–350)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U041_ProfilePictureField_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Input [self, value, initial] → file.size (MAX_SIZE=10485760)`, `value (kiểu)`, `Input [self, value, initial] → action`, `required`, `current_picture`, `upload_only`, `Input [self, value, initial] → pk trong select_<pk>`, `Input [self, value, initial] → file (khi upload)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`Input [self, value, initial] → file.size (MAX_SIZE=10485760)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value (kiểu) | P1: dict | P2: không phải dict (None, str) | không có biên số – chỉ phân hoạch |
| Input [self, value, initial] → action | P1: 'keep'/vắng; P2: 'remove'; P3: 'select_<pk>'; P4: 'upload' | P5: chuỗi không xác định ('foo'); P6: None | không có biên số – chỉ phân hoạch |
| required | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| current_picture | P1: có; P2: None | - | không có biên số – chỉ phân hoạch |
| upload_only | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |
| Input [self, value, initial] → pk trong select_<pk> | P1: số nguyên của ProfilePicture thuộc user | P2: không phải số ('abc',''); P3: pk của user khác/không tồn tại | không có biên số – chỉ phân hoạch |
| Input [self, value, initial] → file (khi upload) | P1: có, đuôi ảnh + content_type ảnh, ảnh hợp lệ | P2: None; P3: đuôi/content_type không hợp lệ; P4: ảnh hỏng | không có biên số – chỉ phân hoạch |
| Input [self, value, initial] → file.size (MAX_SIZE=10485760) | P1: size <= MAX_SIZE | P2: size > MAX_SIZE | max-1=10485759, max=10485760, max+1=10485761 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U041-BB-01 | value: P1; action: P1; required: P2; current_picture: P2; upload_only: P1 | required=False, current_picture=None, upload_only=False | {'action':'keep'} | trả None | Đúng như kết quả mong đợi | Pass |
| U041-BB-02 | value: P1; action: P1; required: P1; current_picture: P1 | required=True, current_picture=<pic> | {'action':'keep'} | trả None | Đúng như kết quả mong đợi | Pass |
| U041-BB-03 | action: P2; required: P2 | required=False | {'action':'remove'} | trả False | Đúng như kết quả mong đợi | Pass |
| U041-BB-04 | action: P3; pk trong select_<pk>: P1; upload_only: P1 | upload_only=False; user u1 có ProfilePicture pk=7 | {'action':'select_7'} | trả ProfilePicture pk=7 | Đúng như kết quả mong đợi | Pass |
| U041-BB-05 | action: P3; upload_only: P2 | upload_only=True | {'action':'select_7'} | ValidationError 'Invalid picture selection.' code='invalid' | Đúng như kết quả mong đợi | Pass |
| U041-BB-06 | action: P4; file: P1; file.size: P1 | required=False | {'action':'upload','file':SimpleUploadedFile('a.png', <png hợp lệ>, 'image/png')} (size ~1KB) | trả về chính file đó | Đúng như kết quả mong đợi | Pass |
| U041-BB-07 | value: P2 | - | value=None | trả None | Đúng như kết quả mong đợi | Pass |
| U041-BB-08 | action: P5 | - | {'action':'foo'} | kỳ vọng ValidationError invalid; thực tế trả None (coi như keep) [NGHI LỖI: action không hợp lệ bị bỏ qua im lặng, bỏ qua cả kiểm tra required] | XFAIL (NGHI LỖI: action không hợp lệ bị bỏ qua im lặng (trả None)) | XFAIL |
| U041-BB-09 | action: P6 | - | {'action':None} | kỳ vọng ValidationError/None; thực tế AttributeError ('NoneType' has no attribute 'startswith') [NGHI LỖI] | XFAIL (NGHI LỖI: action=None gây AttributeError thay vì ValidationError/None) | XFAIL |
| U041-BB-10 | pk trong select_<pk>: P2 | upload_only=False | {'action':'select_abc'} | ValidationError 'Invalid picture selection.' code='invalid' | Đúng như kết quả mong đợi | Pass |
| U041-BB-11 | pk trong select_<pk>: P3 | upload_only=False; pk=8 thuộc user khác | {'action':'select_8'} | ValidationError 'Invalid picture selection.' code='invalid' | Đúng như kết quả mong đợi | Pass |
| U041-BB-12 | file: P2 | - | {'action':'upload','file':None} | ValidationError 'No file was uploaded.' code='required' | Đúng như kết quả mong đợi | Pass |
| U041-BB-13 | file: P3 | - | upload file 'a.png' content_type='application/pdf' | ValidationError 'Please upload an image file (JPG, PNG, GIF, or WebP).' code='invalid' | Đúng như kết quả mong đợi | Pass |
| U041-BB-14 | file: P4 | - | upload 'a.png', image/png, nội dung b'xx' | ValidationError 'Upload a valid image. ...' (từ validate_image) | Đúng như kết quả mong đợi | Pass |
