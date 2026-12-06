# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-308` (`ReviewerForProposalForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/forms/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewerForProposalForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-308 `ReviewerForProposalForm.__init__`
`orga/forms/review.py:82-96` · hàm khởi tạo (`__init__`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `*args, **kwargs` | tham số | `tuple, dict` | truyền xuống `super().__init__(*args, **kwargs)` để khởi tạo `self.submissions`, `self.review_mapping`, `self.fields` |
| `self.submissions` | thuộc tính `self` (do `super().__init__` gán) | `list[Submission]` | rỗng (`[]`); có 1 phần tử; có ≥ 2 phần tử (mỗi phần tử có `id`, `code`, `title`, `track`) |
| `self.review_mapping["submission_to_assigned_reviewers"]` | thuộc tính `self` | `dict[int, list]` | chứa khóa `submission.id` (có reviewer được phân công sẵn); không chứa khóa `submission.id` (mặc định `[]`) |
| `self.get_review_choices_by_track(track)` | phương thức `self` | `callable` | trả về danh sách `choices` cho track tương ứng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.submissions` rỗng (0 phần tử) | Khởi tạo `self._review_choices_by_track = {}`, không thêm field mới vào `self.fields` |
| `self.submissions` có ≥ 1 phần tử | Với mỗi `submission`, tạo `self.fields[submission.code]` là `forms.MultipleChoiceField` với `choices=get_review_choices_by_track(submission.track)`, `widget=EnhancedSelectMultiple`, `initial=initial_assignments` (hoặc `[]` nếu không có trong `review_mapping`), `label=submission.title`, `required=False` |
