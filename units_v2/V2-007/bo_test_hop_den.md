# Kiểm thử Hộp đen hợp nhất — V2-007 (`ProfilePictureField.clean`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_007_ProfilePictureField_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| File.size (MAX_SIZE=10485760) | int / miền có thứ tự (ε = 1) | mức bình thường giữa vùng hợp lệ | max-1=10485759, max=10485760, max+1=10485761 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Value (kiểu), Action, Required, Current_picture, Upload_only, Pk trong select_<pk>, File (khi upload).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value (kiểu) | P1: dict | P2: không phải dict (None, str) |
| Action | P1: 'keep'/vắng; P2: 'remove'; P3: 'select_<pk>'; P4: 'upload' | P5: chuỗi không xác định ('foo'); P6: None |
| Required | P1: True; P2: False | — |
| Current_picture | P1: có; P2: None | — |
| Upload_only | P1: False; P2: True | — |
| Pk trong select_<pk> | P1: số nguyên của ProfilePicture thuộc user | P2: không phải số ('abc',''); P3: pk của user khác/không tồn tại |
| File (khi upload) | P1: có, đuôi ảnh + content_type ảnh, ảnh hợp lệ | P2: None; P3: đuôi/content_type không hợp lệ; P4: ảnh hỏng |
| File.size (MAX_SIZE=10485760) | P1: size <= MAX_SIZE | P2: size > MAX_SIZE |

## 3. Bảng Test Case Hộp đen hợp nhất (17 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
