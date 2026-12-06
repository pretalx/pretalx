# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-317` (`SubmissionValuesMixin.column_prefetches`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/tables/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionValuesMixin.column_prefetches` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-317 `SubmissionValuesMixin.column_prefetches`
`orga/tables/submission.py:116-129` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `columns` | tham số | set[str] | tập tên cột cần hiển thị: rỗng `{}`; chỉ gồm cột thường; chứa `"tags"`/`"resources"`; chứa ≥ 1 cột thuộc `{"room", "start", "start_date", "start_time", "end", "end_date", "end_time"}`; kết hợp |
| `self.event` | thuộc tính `self` | Event \| None | đối tượng sự kiện (truthy) hoặc `None` (falsy) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `columns` không chứa `"tags"`, `"resources"` và (`self.event` falsy hoặc `columns` không giao `slot_columns`) | `[]` |
| `columns` chứa `"tags"` và/hoặc `"resources"` (không thêm slot prefetch) | `["tags"]`, `["resources"]`, hoặc `["tags", "resources"]` theo thứ tự cố định |
| `self.event` truthy và `columns` giao `slot_columns` khác rỗng | Danh sách gồm các lookup `"tags"`/`"resources"` (nếu có) và thêm đúng 1 phần tử `current_slots_prefetch(self.event)` ở cuối |
