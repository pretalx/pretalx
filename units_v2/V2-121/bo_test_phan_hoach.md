# V2-121 · `ReviewAssignment.get_form` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 892–915)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_121_ReviewAssignment_get_form.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.form_type``, ``self.request` (HTMX)`, ``self.request.method``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.form_type` | P1: `"submission"` → `ReviewerForProposalForm`; P2: khác `"submission"` (vd `"reviewer"`) → `ProposalForReviewerForm` | — | không có biên số – chỉ phân hoạch |
| `self.request` (HTMX) | P1: `is_htmx(request)` = `False` (không lọc `submissions`/`reviewers`); P2: `is_htmx(request)` = `True` (lọc theo `POST.get("_field", "")`) | — | không có biên số – chỉ phân hoạch |
| `self.request.method` | P1: `"POST"` → truyền `request.POST` và `request.FILES`; P2: khác `"POST"` (vd `"GET"`) → truyền `None` và `None` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-121-BB-01 | form_type: P1; HTMX: P1; method: P2 | `is_htmx` trả về `False` | `form_type="submission"`, `method="GET"` | Khởi tạo `ReviewerForProposalForm(None, files=None, event=..., prefix="submission", review_mapping=...)` không có `submissions` | Đúng như kết quả mong đợi | Pass |
| V2-121-BB-02 | form_type: P2; HTMX: P1; method: P1 | `is_htmx` trả về `False` | `form_type="reviewer"`, `method="POST"`, `POST={"a": "1"}`, `FILES={"f": "x"}` | Khởi tạo `ProposalForReviewerForm(POST, files=FILES, event=..., prefix="reviewer", review_mapping=...)` không có `reviewers` | Đúng như kết quả mong đợi | Pass |
| V2-121-BB-03 | form_type: P1; HTMX: P2; method: P1 | `is_htmx` trả về `True` | `form_type="submission"`, `method="POST"`, `POST={"_field": "SUB1"}` | Gọi `event.submissions.filter(code="SUB1")` và truyền `submissions=...` vào `ReviewerForProposalForm` | Đúng như kết quả mong đợi | Pass |
| V2-121-BB-04 | form_type: P2; HTMX: P2; method: P1 | `is_htmx` trả về `True` | `form_type="reviewer"`, `method="POST"`, `POST={"_field": "REV1"}` | Gọi `event.reviewers.filter(code="REV1")` và truyền `reviewers=...` vào `ProposalForReviewerForm` | Đúng như kết quả mong đợi | Pass |
| V2-121-BB-05 | form_type: P1; HTMX: P2; method: P2 | `is_htmx` trả về `True`, `POST={}` (thiếu `"_field"`) | `form_type="submission"`, `method="GET"`, `POST={}` | Gọi `event.submissions.filter(code="")`, truyền `data=None`, `files=None`, `submissions=...` | Đúng như kết quả mong đợi | Pass |
