# U324 · `ImageField.validate` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 181–185)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U324_ImageField_validate.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| value (kiểu) | P1: UploadedFile ảnh hợp lệ; P2: File đã lưu (không phải UploadedFile) -> không kiểm tra ảnh; P3: None/'' khi required=False | P4: UploadedFile hỏng/không phải ảnh; P5: None khi required=True | không có biên số – chỉ phân hoạch |
| đuôi file | P1: .png/.jpg/.jpeg/.gif/.webp (không phân biệt hoa thường) | P2: đuôi khác (.svg, .pdf, không đuôi) | không có biên số – chỉ phân hoạch |
| value.size (byte), max_size=10485760 | P1: 0 < size <= max_size | P2: size > max_size | max-1=10485759, max=10485760, max+1=10485761 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U324-BB-01 | value: P1; đuôi file: P1; value.size: P1 | ImageField(required=False) | SimpleUploadedFile('A.PNG', <png 1x1 hợp lệ>, 'image/png') (đuôi viết hoa) | không raise | Đúng như kết quả mong đợi | Pass |
| U324-BB-02 | value: P2 | File('x.png') đã lưu, nội dung bất kỳ | value=FieldFile | không raise, validate_image không được gọi | Đúng như kết quả mong đợi | Pass |
| U324-BB-03 | value: P3 | required=False | value=None | không raise | Đúng như kết quả mong đợi | Pass |
| U324-BB-04 | value: P4 | required=False | SimpleUploadedFile('a.png', b'not an image') | ValidationError 'Upload a valid image. The file you uploaded was either not an image or a corrupted image.' | Đúng như kết quả mong đợi | Pass |
| U324-BB-05 | value: P5 | required=True | value=None | ValidationError 'This field is required.' | Đúng như kết quả mong đợi | Pass |
| U324-BB-06 | đuôi file: P2 | required=False | SimpleUploadedFile('a.svg', <svg>) | ValidationError 'This filetype (.svg) is not allowed, it has to be one of the following: .png, .jpg, .jpeg, .gif, .webp' | Đúng như kết quả mong đợi | Pass |
