### U049 `set_submission_state`
`submission/domain/submission.py:190-265` · hàm · CC 15

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | trạng thái hiện tại |
| `new_state` | tham số | str | bằng trạng thái hiện tại; `SUBMITTED` từ nháp / chưa có; `REJECTED` / `CANCELED` / `WITHDRAWN`; `ACCEPTED` (từ `CONFIRMED` / từ trạng thái khác); khác |
| `person`, `orga`, `from_pending` | tham số | — | — |
| plugin | tín hiệu | — | từ chối; không |

**Output**: `None`

| Điều kiện | Kết quả |
|---|---|
| Trạng thái không đổi | Chỉ xóa trạng thái chờ |
| Không phải lần nộp đầu, plugin từ chối | `SubmissionError` |
| Còn lại | Đặt trạng thái mới, xóa trạng thái chờ, lưu; đồng bộ slot; gửi tín hiệu đổi trạng thái (cũ = `None` nếu là nháp) |
| — Sang `REJECTED` / `CANCELED` / `WITHDRAWN` | Bỏ đánh dấu nổi bật |
| — Trạng thái cũ hoặc mới thuộc nhóm được chấp nhận | Làm mới thay đổi lịch chưa phát hành (khi commit) |
| — Không phải lần nộp đầu | Ghi nhật ký theo trạng thái mới, kèm trạng thái cũ và `from_pending` |
| — Sang `REJECTED`, hoặc `ACCEPTED` không từ `CONFIRMED` | Gửi thư quyết định |
