# U112 · `AnswerSerializer.validate` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/question.py` (dòng 274–297)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U112_AnswerSerializer_validate.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `data['options'] – số phần tử khác nhau (len(set))`, `Input [self, data] → question (data hoặc fallback instance)`, `Input [self, data] → question.variant`, `data['answer_file'] (đuôi file)`, `Input [self, data] → question.allowed_file_types`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`data['options'] – số phần tử khác nhau (len(set))`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self, data] → question (data hoặc fallback instance) | P1: có trong data; P2: lấy từ self.instance khi partial update |  | không có biên số – chỉ phân hoạch |
| Input [self, data] → question.variant | P1: MULTIPLE; P2: FILE; P3: khác (TEXT, CHOICES, ...) |  | không có biên số – chỉ phân hoạch |
| data['options'] – số phần tử khác nhau (len(set)) | P1: min_options<=count<=max_options; P2: min/max None (không giới hạn) | P3: count<min_options; P4: count>max_options | min=2,max=4: count 1, 2, 3, 4, 5; thêm 0 |
| data['answer_file'] (đuôi file) | P1: không có file; P2: đuôi thuộc danh sách cho phép (không phân biệt hoa thường) | P3: đuôi không cho phép; P4: không có đuôi | không có biên số – chỉ phân hoạch |
| Input [self, data] → question.allowed_file_types | P1: None/[] (mặc định DOCUMENT_UPLOAD_TYPES); P2: token hợp lệ ('image/*', 'application/pdf') | P3: token lạ | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U112-BB-01 | question: P1; variant: P1; options: P1; file: P1; allowed: P1 | Question MULTIPLE min_options=2, max_options=4, có option o1..o5, allowed_file_types=None | data={'question': q, 'options': [o1,o2,o3]} (không có answer_file) | Trả về data không đổi | Đúng như kết quả mong đợi | Pass |
| U112-BB-02 | question: P2; variant: P2; file: P2; allowed: P2 | Answer hiện có với question FILE allowed_file_types=['image/*']; partial update | data={'answer_file': file tên 'photo.JPG'} (không có question) | Dùng instance.question; đuôi .jpg (lower) hợp lệ → trả về data | Đúng như kết quả mong đợi | Pass |
| U112-BB-03 | question: P1; variant: P3 | Question CHOICES min/max None, có o1..o5 | data={'question': q, 'options': [o1,o2,o3,o4,o5]} | Không kiểm tra số lượng option (không phải MULTIPLE); trả về data | Đúng như kết quả mong đợi | Pass |
| U112-BB-04 | variant: P1; options: P3 | Question MULTIPLE min_options=3, max_options=None | options=[o1,o1,o2] (trùng lặp) | len(set)=2 <3 → ValidationError ở 'options' | Đúng như kết quả mong đợi | Pass |
| U112-BB-05 | variant: P2; file: P3 | Question FILE allowed_file_types=['image/*'] | answer_file name='virus.exe' | ValidationError {'answer_file': 'This file type is not allowed for this question, it has to be one of: .png, .jpg, .jpeg, .gif, .webp'} | Đúng như kết quả mong đợi | Pass |
| U112-BB-06 | variant: P2; file: P4 | Question FILE allowed_file_types=None | answer_file name='README' | ValidationError ở 'answer_file' (suffix '' không thuộc danh sách) | Đúng như kết quả mong đợi | Pass |
| U112-BB-07 | variant: P2; allowed: P3 | Question FILE allowed_file_types=['foo/bar'] (dữ liệu cũ/lạ) | answer_file name='a.pdf' | Mong đợi ValidationError 400; thực tế resolve_file_types ném KeyError('foo/bar') → 500 [NGHI LỖI: token lạ trong allowed_file_types gây KeyError không được bắt] | XFAIL (NGHI LỖI: token lạ trong allowed_file_types gây KeyError không được bắt) | XFAIL |
