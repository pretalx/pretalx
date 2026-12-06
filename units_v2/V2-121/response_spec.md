# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-121` (`ReviewAssignment.get_form`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewAssignment.get_form` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-121 `ReviewAssignment.get_form`
`orga/views/review.py:892-915` · phương thức · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.form_type` | thuộc tính `self` | `str` | `"submission"` (dùng `ReviewerForProposalForm`); giá trị khác như `"reviewer"` (dùng `ProposalForReviewerForm`) |
| `self.request` | thuộc tính `self` | HTTP request | thường (`is_htmx(request)` = `False`) hoặc HTMX (`is_htmx(request)` = `True`); `method` là `"POST"` hoặc khác `"POST"` (vd `"GET"`); `POST` chứa khóa `"_field"` (hoặc không có → mặc định `""`); có `FILES` và `event` (với `event.submissions.filter`, `event.reviewers.filter`) |
| `self.review_mapping` | thuộc tính `self` | `dict` | ánh xạ dữ liệu review truyền vào tham số `review_mapping` của form |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.form_type == "submission"`, không HTMX | Khởi tạo `ReviewerForProposalForm` với `data`/`files` (nếu `POST`, ngược lại `None`), `event`, `prefix="submission"`, `review_mapping`, không có `submissions`/`reviewers` |
| `self.form_type != "submission"`, không HTMX | Khởi tạo `ProposalForReviewerForm` với `data`/`files`, `event`, `prefix=self.form_type`, `review_mapping`, không có `submissions`/`reviewers` |
| `self.form_type == "submission"`, HTMX | Truyền thêm `submissions=event.submissions.filter(code=request.POST.get("_field", ""))` cho `ReviewerForProposalForm` |
| `self.form_type != "submission"`, HTMX | Truyền thêm `reviewers=event.reviewers.filter(code=request.POST.get("_field", ""))` cho `ProposalForReviewerForm` |
