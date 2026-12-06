# Kiểm thử Hộp đen hợp nhất — V2-101 (`AnswerSerializer.validate`)

- **File nguồn:** `src/pretalx/api/serializers/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_101_AnswerSerializer_validate.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lựa chọn khác nhau trong `data['options']` | Số lượng phần tử (bước nhảy 1) | 3 lựa chọn | với `min=2, max=4`: `0` (biên rỗng, không thể < 0), `1` (`min-1`), `2` (`=min`), `4` (`=max`), `5` (`max+1`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Câu hỏi (`data` hoặc lấy từ `instance`), Loại câu hỏi (`question.variant`), Đuôi tệp đính kèm (`data['answer_file']`), Loại tệp được phép (`question.allowed_file_types`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Câu hỏi (`data` hoặc lấy từ `instance`) | P1: có trong data; P2: lấy từ self.instance khi cập nhật một phần | — |
| Loại câu hỏi (`question.variant`) | P1: MULTIPLE; P2: FILE; P3: loại khác (TEXT, CHOICES, ...) | — |
| Số lựa chọn khác nhau trong `data['options']` | P1: min_options <= số lượng <= max_options; P2: min/max là None (không giới hạn) | P3: số lượng < min_options; P4: số lượng > max_options |
| Đuôi tệp đính kèm (`data['answer_file']`) | P1: không có tệp; P2: đuôi thuộc danh sách cho phép (không phân biệt hoa thường) | P3: đuôi không cho phép; P4: không có đuôi |
| Loại tệp được phép (`question.allowed_file_types`) | P1: None hoặc [] (mặc định DOCUMENT_UPLOAD_TYPES); P2: giá trị hợp lệ ('image/*', 'application/pdf') | P3: giá trị lạ (không tồn tại) |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-101-BB-01` | Phân hoạch | question: P1; variant: P1; options: P1; file: P1; allowed: P1 | Question MULTIPLE min_options=2, max_options=4, có option o1..o5, allowed_file_types=None | data={'question': q, 'options': [o1,o2,o3]} (không có answer_file) | Trả về data không đổi | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-02` | Phân hoạch | question: P2; variant: P2; file: P2; allowed: P2 | Answer hiện có với question FILE allowed_file_types=['image/*']; partial update | data={'answer_file': file tên 'photo.JPG'} (không có question) | Dùng instance.question; đuôi .jpg (lower) hợp lệ → trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-03` | Phân hoạch | question: P1; variant: P3 | Question CHOICES min/max None, có o1..o5 | data={'question': q, 'options': [o1,o2,o3,o4,o5]} | Không kiểm tra số lượng option (không phải MULTIPLE); trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-04` | Phân hoạch | variant: P1; options: P3 | Question MULTIPLE min_options=3, max_options=None | options=[o1,o1,o2] (trùng lặp) | len(set)=2 <3 → ValidationError ở 'options' | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-05` | Phân hoạch | variant: P2; file: P3 | Question FILE allowed_file_types=['image/*'] | answer_file name='virus.exe' | ValidationError {'answer_file': 'This file type is not allowed for this question, it has to be one of: .png, .jpg, .jpeg, .gif, .webp'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-06` | Phân hoạch | variant: P2; file: P4 | Question FILE allowed_file_types=None | answer_file name='README' | ValidationError ở 'answer_file' (suffix '' không thuộc danh sách) | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-07` | Phân hoạch | variant: P2; allowed: P3 | Question FILE allowed_file_types=['foo/bar'] (dữ liệu cũ/lạ) | answer_file name='a.pdf' | Mong đợi ValidationError 400; thực tế resolve_file_types ném KeyError('foo/bar') → 500 [NGHI LỖI: token lạ trong allowed_file_types gây KeyError không được bắt] | Fail (NGHI LỖI: token lạ trong allowed_file_types gây KeyError không được bắt) | **Fail** |
| `V2-101-BB-08` | Biên | options: P1 / min (count=2) | Question MULTIPLE min_options=2, max_options=4, có option o1..o5 | options=[o1,o2] | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-09` | Biên | options: P1 / max (count=4) | như trên | options=[o1,o2,o3,o4] | Trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-10` | Biên | options: P2 / count=0 | MULTIPLE min_options=None, max_options=None | options=[] | Trả về data (không kiểm tra số lượng) | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-11` | Cận biên | options: P3 / min-1 (count=1) | Question MULTIPLE min_options=2, max_options=4, có option o1..o5 | options=[o1] | ValidationError {'options': [... 'You selected 1 options.']} | Đúng như kết quả mong đợi | **Pass** |
| `V2-101-BB-12` | Cận biên | options: P4 / max+1 (count=5) | như trên | options=[o1,o2,o3,o4,o5] | ValidationError {'options': [... 'You selected 5 options.']} | Đúng như kết quả mong đợi | **Pass** |
