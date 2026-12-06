# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-064` (`SubmissionTable.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionTable.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-064 `SubmissionTable.__init__`
`orga/tables/submission.py:349-366` · hàm khởi tạo (`__init__`) · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `can_view_speakers` | tham số | bool \| None | `None` (tự suy từ `self.has_event_permission("person.orga_list_speakerprofile")`); `True`; `False` |
| `self.has_update_permission` | thuộc tính `self` | bool | `True`; `False` |
| `self.event` | thuộc tính `self` | Event \| None | `None`; sự kiện với `get_feature_flag("attendee_signup")` trả về `True` hoặc `False` |
| `self.exclude` | thuộc tính `self` (sau `super().__init__`) | Iterable[str] | danh sách/tuple cột loại trừ ban đầu |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `can_view_speakers is None` | Gán `self.can_view_speakers = self.has_event_permission("person.orga_list_speakerprofile")` |
| `not can_view_speakers` | Thêm `"speakers"`, `"speaker_ids"` vào `self.exclude` |
| `not self.has_update_permission` | Thêm `"is_featured"`, `"actions"`, `"internal_notes"` vào `self.exclude` |
| `not (self.has_update_permission and can_view_speakers)` | Thêm `"speaker_emails"` vào `self.exclude` |
| `not (self.event and self.event.get_feature_flag("attendee_signup"))` | Thêm `"requires_signup"`, `"attendee_signup_count"` vào `self.exclude` |
| Đủ tất cả quyền và bật `attendee_signup` | Không thêm cột nào vào `self.exclude` |
