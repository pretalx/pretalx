# Kiểm thử Hộp đen hợp nhất — V2-007 (`ProfilePictureField.clean`)

- **File nguồn:** `src/pretalx/common/forms/fields.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_007_ProfilePictureField_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Kích thước tệp tải lên (file.size) | Số nguyên (bước nhảy 1) | 1024 byte | 10485759 byte (cận dưới), 10485760 byte (biên tối đa 10 MB), 10485761 byte (cận trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kiểu dữ liệu đầu vào, Hành động yêu cầu, Cờ bắt buộc có ảnh, Ảnh đại diện hiện tại, Chế độ chỉ cho tải lên, Mã ảnh chọn sẵn, Tệp ảnh tải lên.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Kiểu dữ liệu đầu vào (value) | P1: Từ điển (dict) | I1: Không phải từ điển (None hoặc chuỗi) |
| Hành động yêu cầu (action) | P1: 'keep' hoặc vắng; P2: 'remove'; P3: 'select_<pk>'; P4: 'upload' | I1: Chuỗi không xác định ('foo'); I2: None |
| Cờ bắt buộc có ảnh (required) | P1: Bật (True); P2: Tắt (False) | — |
| Ảnh đại diện hiện tại (current_picture) | P1: Đã có ảnh; P2: Chưa có (None) | — |
| Chế độ chỉ cho tải lên (upload_only) | P1: Tắt (False); P2: Bật (True) | — |
| Mã ảnh chọn sẵn (pk trong select_<pk>) | P1: Số nguyên thuộc ảnh của người dùng hiện tại | I1: Không phải số nguyên ('abc'); I2: Mã ảnh không tồn tại hoặc thuộc người dùng khác |
| Tệp ảnh tải lên (file) | P1: Có tệp đúng đuôi ảnh và kiểu MIME và nội dung ảnh hợp lệ | I1: Không có tệp (None); I2: Đuôi tệp hoặc kiểu MIME không hợp lệ; I3: Nội dung tệp ảnh bị hỏng |
| Kích thước tệp tải lên (file.size) | P1: Nhỏ hơn hoặc bằng 10485760 byte (10 MB) | I1: Lớn hơn 10485760 byte |

## 3. Bảng Test Case Hộp đen hợp nhất (17 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-007-BB-01` | Phân hoạch | value: P1; action: P1; required: P2; current_picture: P2; upload_only: P1 | required=False, current_picture=None, upload_only=False | {'action':'keep'} | trả None | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-02` | Phân hoạch | value: P1; action: P1; required: P1; current_picture: P1 | required=True, current_picture=<pic> | {'action':'keep'} | trả None | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-03` | Phân hoạch | action: P2; required: P2 | required=False | {'action':'remove'} | trả False | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-04` | Phân hoạch | action: P3; pk trong select_<pk>: P1; upload_only: P1 | upload_only=False; user u1 có ProfilePicture pk=7 | {'action':'select_7'} | trả ProfilePicture pk=7 | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-05` | Phân hoạch | action: P3; upload_only: P2 | upload_only=True | {'action':'select_7'} | ValidationError 'Invalid picture selection.' code='invalid' | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-06` | Phân hoạch | action: P4; file: P1; file.size: P1 | required=False | {'action':'upload','file':SimpleUploadedFile('a.png', <png hợp lệ>, 'image/png')} (size ~1KB) | trả về chính file đó | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-07` | Phân hoạch | value: I1 | - | value=None | trả None | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-08` | Phân hoạch | action: I1 | - | {'action':'foo'} | kỳ vọng ValidationError invalid; thực tế trả None (coi như keep) [NGHI LỖI: action không hợp lệ bị bỏ qua im lặng, bỏ qua cả kiểm tra required] | Fail (NGHI LỖI: action không hợp lệ bị bỏ qua im lặng (trả None)) | **Fail** |
| `V2-007-BB-09` | Phân hoạch | action: I2 | - | {'action':None} | kỳ vọng ValidationError/None; thực tế AttributeError ('NoneType' has no attribute 'startswith') [NGHI LỖI] | Fail (NGHI LỖI: action=None gây AttributeError thay vì ValidationError/None) | **Fail** |
| `V2-007-BB-10` | Phân hoạch | pk trong select_<pk>: I1 | upload_only=False | {'action':'select_abc'} | ValidationError 'Invalid picture selection.' code='invalid' | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-11` | Phân hoạch | pk trong select_<pk>: I2 | upload_only=False; pk=8 thuộc user khác | {'action':'select_8'} | ValidationError 'Invalid picture selection.' code='invalid' | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-12` | Phân hoạch | file: I1 | - | {'action':'upload','file':None} | ValidationError 'No file was uploaded.' code='required' | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-13` | Phân hoạch | file: I2 | - | upload file 'a.png' content_type='application/pdf' | ValidationError 'Please upload an image file (JPG, PNG, GIF, or WebP).' code='invalid' | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-14` | Phân hoạch | file: I3 | - | upload 'a.png', image/png, nội dung b'xx' | ValidationError 'Upload a valid image. ...' (từ validate_image) | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-15` | Biên | file.size: 10485760 byte (biên tối đa) | size=10485760 | {'action':'upload','file':f} | trả f | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-16` | Cận biên | file.size: 10485759 byte (cận dưới) | file png hợp lệ, size mock=10485759 | {'action':'upload','file':f} | trả f | Đúng như kết quả mong đợi | **Pass** |
| `V2-007-BB-17` | Cận biên | file.size: 10485761 byte (cận trên, vùng I1) | size=10485761 | {'action':'upload','file':f} | ValidationError 'Please do not upload files larger than 10 MB!' code='invalid' [NGHI LỖI: chuỗi '10 MB' cố định, sai nếu cấu hình files.upload_limit khác 10] | Đúng như kết quả mong đợi | **Pass** |
