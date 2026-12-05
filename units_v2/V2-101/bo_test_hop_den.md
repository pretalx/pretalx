# Bộ kiểm thử Hộp đen hợp nhất — V2-101 (`AnswerSerializer.validate`)

- **File nguồn:** `src/pretalx/api/serializers/question.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_101_AnswerSerializer_validate.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `data['options'] – số phần tử khác nhau (len(set))` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: min=2,max=4: count 1, 2, 3, 4, 5; thêm 0.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Input [self, data] → question (data hoặc fallback instance)`, `Input [self, data] → question.variant`, `data['answer_file'] (đuôi file)`, `Input [self, data] → question.allowed_file_types`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Input [self, data] → question (data hoặc fallback instance)` | date (YYYY-MM-DD) | Norm (mặc định hợp lệ) | P1: có trong data; P2: lấy từ self.instance khi partial update | - | Không có biên số – chỉ phân hoạch |
| `Input [self, data] → question.variant` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: MULTIPLE; P2: FILE; P3: khác (TEXT, CHOICES, ...) | - | Không có biên số – chỉ phân hoạch |
| `data['options'] – số phần tử khác nhau (len(set))` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: min_options<=count<=max_options; P2: min/max None (không giới hạn) | P3: count<min_options; P4: count>max_options | min=2,max=4: count 1, 2, 3, 4, 5; thêm 0 |
| `data['answer_file'] (đuôi file)` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: không có file; P2: đuôi thuộc danh sách cho phép (không phân biệt hoa thường) | P3: đuôi không cho phép; P4: không có đuôi | Không có biên số – chỉ phân hoạch |
| `Input [self, data] → question.allowed_file_types` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None/[] (mặc định DOCUMENT_UPLOAD_TYPES); P2: token hợp lệ ('image/*', 'application/pdf') | P3: token lạ | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U112-BB-01` | Phân hoạch | question: P1; variant: P1; options: P1; file: P1; allowed: P1 | Question MULTIPLE min_options=2, max_options=4, có option o1..o5, allowed_file_types=None | data={'question': q, 'options': [o1,o2,o3]} (không có answer_file) | Trả về data không đổi | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-02` | Phân hoạch | question: P2; variant: P2; file: P2; allowed: P2 | Answer hiện có với question FILE allowed_file_types=['image/*']; partial update | data={'answer_file': file tên 'photo.JPG'} (không có question) | Dùng instance.question; đuôi .jpg (lower) hợp lệ → trả về data | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-03` | Phân hoạch | question: P1; variant: P3 | Question CHOICES min/max None, có o1..o5 | data={'question': q, 'options': [o1,o2,o3,o4,o5]} | Không kiểm tra số lượng option (không phải MULTIPLE); trả về data | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-04` | Phân hoạch | variant: P1; options: P3 | Question MULTIPLE min_options=3, max_options=None | options=[o1,o1,o2] (trùng lặp) | len(set)=2 <3 → ValidationError ở 'options' | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-05` | Phân hoạch | variant: P2; file: P3 | Question FILE allowed_file_types=['image/*'] | answer_file name='virus.exe' | ValidationError {'answer_file': 'This file type is not allowed for this question, it has to be one of: .png, .jpg, .jpeg, .gif, .webp'} | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-06` | Phân hoạch | variant: P2; file: P4 | Question FILE allowed_file_types=None | answer_file name='README' | ValidationError ở 'answer_file' (suffix '' không thuộc danh sách) | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-07` | Phân hoạch | variant: P2; allowed: P3 | Question FILE allowed_file_types=['foo/bar'] (dữ liệu cũ/lạ) | answer_file name='a.pdf' | Mong đợi ValidationError 400; thực tế resolve_file_types ném KeyError('foo/bar') → 500 [NGHI LỖI: token lạ trong allowed_file_types gây KeyError không được bắt] | XFAIL (NGHI LỖI: token lạ trong allowed_file_types gây KeyError không được bắt) | **XFAIL** |
| `U112-BB-08` | Biên | options: P1 / min (count=2) | Question MULTIPLE min_options=2, max_options=4, có option o1..o5 | options=[o1,o2] | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-09` | Biên | options: P1 / max (count=4) | như trên | options=[o1,o2,o3,o4] | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-10` | Biên | options: P2 / count=0 | MULTIPLE min_options=None, max_options=None | options=[] | Trả về data (không kiểm tra số lượng) | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-11` | Cận biên | options: P3 / min-1 (count=1) | Question MULTIPLE min_options=2, max_options=4, có option o1..o5 | options=[o1] | ValidationError {'options': [... 'You selected 1 options.']} | Đúng như kết quả mong đợi | **Pass** |
| `U112-BB-12` | Cận biên | options: P4 / max+1 (count=5) | như trên | options=[o1,o2,o3,o4,o5] | ValidationError {'options': [... 'You selected 5 options.']} | Đúng như kết quả mong đợi | **Pass** |
