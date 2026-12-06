# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-126` (`QuestionOrgaForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/interfaces/forms/question.py`

Dưới đây là đặc tả Input / Output của unit `QuestionOrgaForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-126 `QuestionOrgaForm.__init__`
`submission/interfaces/forms/question.py:440-461` · hàm khởi tạo (`__init__`) · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số keyword-only | đối tượng sự kiện | có `has_active_tracks` (`bool`), `tracks.all()`, `submission_types.count()` (`int >= 0`), `submission_types.all()`, `teams.all()` |
| `self.instance.target` | thuộc tính `instance` | `QuestionTarget` | `QuestionTarget.SUBMISSION`, `QuestionTarget.SPEAKER`, `QuestionTarget.REVIEWER` |
| `option_formset` | tham số keyword-only | đối tượng formset \| `None` | `None` (mặc định) hoặc formset truyền vào |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi trường hợp | Gán `self.event = event`, `self.option_formset = option_formset`, `self.instance.event = event`, `self.target = self.instance.target`; đặt `fields["icon"].required = False`, `fields["identifier"].required = False`; gán `fields["limit_teams"].queryset = event.teams.all()` |
| `self.target == QuestionTarget.REVIEWER` | Xóa trường `"is_visible_to_reviewers"` khỏi `self.fields` |
| `self.target != QuestionTarget.REVIEWER` | Giữ trường `"is_visible_to_reviewers"` |
| `self.target != QuestionTarget.SUBMISSION` hoặc `not event.has_active_tracks` | Xóa trường `"tracks"` khỏi `self.fields`; ngược lại gán `fields["tracks"].queryset = event.tracks.all()` |
| `self.target != QuestionTarget.SUBMISSION` hoặc `event.submission_types.count() == 0` | Xóa trường `"submission_types"` khỏi `self.fields`; ngược lại gán `fields["submission_types"].queryset = event.submission_types.all()` |
