### U305 `submission_state_facets`
`submission/domain/queries/submission.py:196-215` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | — |
| `usable_states` | tham số | list hoặc `None` | `None` / rỗng; có |

**Output**: dict

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `{<trạng thái>: số bài, "pending_state__<trạng thái>": số bài có trạng thái chờ đó}` |
| Có `usable_states` | Chỉ đếm bài có trạng thái trong danh sách (cả hai nhóm) |
