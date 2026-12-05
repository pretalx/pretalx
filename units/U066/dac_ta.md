### U066 `create_submission`
`submission/domain/submission.py:36-103` · hàm · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | trạng thái `DRAFT`; `SUBMITTED`; khác; mới / đã lưu; có / không có ảnh; có / không có mã truy cập |
| `user` | tham số | `User` | — |
| `orga` | tham số | bool | — |
| `speakers`, `tags`, `invite_addresses` | tham số | tuple | rỗng; có |
| `send_initial_mails` | tham số | bool | False; True |
| plugin | tín hiệu | — | từ chối (`SubmissionError`); không |

**Output**: `submission`

| Điều kiện | Kết quả |
|---|---|
| Trạng thái không phải `DRAFT` / `SUBMITTED` và plugin từ chối | `SubmissionError` |
| Còn lại | Lưu bài (nếu mới); đồng bộ slot; đặt tag nếu có; thêm diễn giả; ghi nhật ký `.create` (bỏ qua nếu nháp); xử lý lời mời |
| — Không phải nháp | Gửi tín hiệu đổi trạng thái (cũ = `None`) |
| — Có ảnh | Xử lý ảnh |
| — Có mã truy cập, không phải nháp | Dùng một lượt mã (U304) |
| — `send_initial_mails` | Xếp hàng thư xác nhận |
