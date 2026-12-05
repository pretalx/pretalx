### U254 `set_pending_state`
`submission/domain/submission.py:407-419` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | trạng thái chờ cũ thuộc / không thuộc nhóm được chấp nhận |
| `new_state` | tham số | str hoặc `None` | bằng trạng thái hiện tại; thuộc nhóm được chấp nhận; khác / `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `new_state` bằng trạng thái hiện tại | `SubmissionError` "A proposal's pending state cannot be the same as its current state." |
| Còn lại | Lưu trạng thái chờ mới |
| — Trạng thái chờ cũ hoặc mới thuộc nhóm được chấp nhận | Đồng bộ slot |
