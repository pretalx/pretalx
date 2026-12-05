# Bộ kiểm thử Hộp đen hợp nhất — V2-121 (`ReviewAssignment.get_form`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_121_ReviewAssignment_get_form.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.form_type`, `self.request (HTMX)`, `self.request.method`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.form_type` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'submission' → ReviewerForProposalForm; P2: khác 'submission' (vd 'reviewer') → ProposalForReviewerForm | — | không có biên số – chỉ phân hoạch |
| `self.request (HTMX)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: is_htmx(request) = False (không lọc submissions/reviewers); P2: is_htmx(request) = True (lọc theo POST.get('_field', '')) | — | không có biên số – chỉ phân hoạch |
| `self.request.method` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: 'POST' → truyền request.POST và request.FILES; P2: khác 'POST' (vd 'GET') → truyền None và None | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-121-BB-01` | Phân hoạch | form_type: P1; HTMX: P1; method: P2 | is_htmx trả về False | form_type='submission', method='GET' | Khởi tạo ReviewerForProposalForm(None, files=None, event=..., prefix='submission', review_mapping=...) không có submissions | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-02` | Phân hoạch | form_type: P2; HTMX: P1; method: P1 | is_htmx trả về False | form_type='reviewer', method='POST', POST={'a': '1'}, FILES={'f': 'x'} | Khởi tạo ProposalForReviewerForm(POST, files=FILES, event=..., prefix='reviewer', review_mapping=...) không có reviewers | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-03` | Phân hoạch | form_type: P1; HTMX: P2; method: P1 | is_htmx trả về True | form_type='submission', method='POST', POST={'_field': 'SUB1'} | Gọi event.submissions.filter(code='SUB1') và truyền submissions=... vào ReviewerForProposalForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-04` | Phân hoạch | form_type: P2; HTMX: P2; method: P1 | is_htmx trả về True | form_type='reviewer', method='POST', POST={'_field': 'REV1'} | Gọi event.reviewers.filter(code='REV1') và truyền reviewers=... vào ProposalForReviewerForm | Đúng như kết quả mong đợi | **Pass** |
| `V2-121-BB-05` | Phân hoạch | form_type: P1; HTMX: P2; method: P2 | is_htmx trả về True, POST={} (thiếu '_field') | form_type='submission', method='GET', POST={} | Gọi event.submissions.filter(code=''), truyền data=None, files=None, submissions=... | Đúng như kết quả mong đợi | **Pass** |
