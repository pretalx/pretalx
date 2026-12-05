# Kiểm thử Hộp đen hợp nhất — V2-121 (`ReviewAssignment.get_form`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_121_ReviewAssignment_get_form.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.form_type | P1: 'submission' → ReviewerForProposalForm; P2: khác 'submission' (vd 'reviewer') → ProposalForReviewerForm | — |
| Self.request (HTMX) | P1: is_htmx(request) = False (không lọc submissions/reviewers); P2: is_htmx(request) = True (lọc theo POST.get('_field', '')) | — |
| Self.request.method | P1: 'POST' → truyền request.POST và request.FILES; P2: khác 'POST' (vd 'GET') → truyền None và None | — |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-121-BB-01` | Phân hoạch | form_type: P1; HTMX: P1; method: P2 | is_htmx trả về False | form_type='submission', method='GET' | Khởi tạo ReviewerForProposalForm(None, files=None, event=..., prefix='submission', review_mapping=...) không có submissions | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-02` | Phân hoạch | form_type: P2; HTMX: P1; method: P1 | is_htmx trả về False | form_type='reviewer', method='POST', POST={'a': '1'}, FILES={'f': 'x'} | Khởi tạo ProposalForReviewerForm(POST, files=FILES, event=..., prefix='reviewer', review_mapping=...) không có reviewers | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-03` | Phân hoạch | form_type: P1; HTMX: P2; method: P1 | is_htmx trả về True | form_type='submission', method='POST', POST={'_field': 'SUB1'} | Gọi event.submissions.filter(code='SUB1') và truyền submissions=... vào ReviewerForProposalForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-04` | Phân hoạch | form_type: P2; HTMX: P2; method: P1 | is_htmx trả về True | form_type='reviewer', method='POST', POST={'_field': 'REV1'} | Gọi event.reviewers.filter(code='REV1') và truyền reviewers=... vào ProposalForReviewerForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-05` | Phân hoạch | form_type: P1; HTMX: P2; method: P2 | is_htmx trả về True, POST={} (thiếu '_field') | form_type='submission', method='GET', POST={} | Gọi event.submissions.filter(code=''), truyền data=None, files=None, submissions=... | Đúng như kết quả mong đợi | **Pass** |
