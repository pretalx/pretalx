# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-304` (`WriteTeamsMailForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/interfaces/forms/compose.py`

Dưới đây là đặc tả Input / Output của unit `WriteTeamsMailForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-304 `WriteTeamsMailForm.__init__`
`mail/interfaces/forms/compose.py:44-61` · hàm khởi tạo (`__init__`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `*args, **kwargs` | tham số | `tuple, dict` | truyền xuống `super().__init__(*args, **kwargs)` để khởi tạo `self.event` và `self.fields` (gồm `"skip_queue"`, `"recipients"`) |
| `event_reviewer_teams(self.event)` | trạng thái từ `self.event` | `QuerySet / list[Team]` | rỗng (`[]`); có ≥ 1 nhóm reviewer |
| `self.event.teams.exclude(is_reviewer=True)` | trạng thái từ `self.event` | `QuerySet / list[Team]` | rỗng (`[]`); có ≥ 1 nhóm khác |
| `self.event.teams.all()` | trạng thái từ `self.event` | `QuerySet / list[Team]` | danh sách toàn bộ nhóm của sự kiện (khi 1 trong 2 tập trên rỗng) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi trường hợp hợp lệ | Loại bỏ trường `"skip_queue"` khỏi `self.fields` |
| Có cả `reviewer_teams` và `other_teams` (đều không rỗng) | Gán `self.fields["recipients"].choices` thành 2 nhóm optgroup: `[(_("Reviewers"), [(t.pk, t.name), ...]), (_("Other teams"), [(t.pk, t.name), ...])]` |
| Một trong hai (hoặc cả hai) tập rỗng | Gán `self.fields["recipients"].choices` thành danh sách phẳng `[(t.pk, t.name) for t in self.event.teams.all()]` |
