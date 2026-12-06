# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-229` (`SubmissionsListView.drafts`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/views/user.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionsListView.drafts` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-229 `SubmissionsListView.drafts`
`cfp/views/user.py:249-259` · thuộc tính (`@context`, `@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.event` | thuộc tính `self` | Event | sự kiện hiện tại dùng để lọc `Submission.all_objects.filter(event=...)` và gán vào `draft.event` |
| `self.request.user` | thuộc tính `self` | User | người dùng hiện tại dùng để lọc `speakers__user=...` |
| Kết quả truy vấn bản nháp | nguồn dữ liệu đầu vào (`Submission.all_objects`) | list[Submission] | danh sách rỗng `[]` (0 bản nháp) hoặc có ≥ 1 bản nháp trạng thái `SubmissionStates.DRAFT` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bản nháp (`[]`) | Trả về `[]`, gọi `Submission.all_objects.filter(event=..., speakers__user=..., state=SubmissionStates.DRAFT).with_cfp_page_data()` |
| Có ≥ 1 bản nháp | Gán `draft.event = self.request.event` cho từng phần tử và trả về danh sách `drafts` |
