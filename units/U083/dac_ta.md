### U083 `available_submission_types_for_submitter`
`submission/domain/submission.py:685-724` · hàm · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | CfP mở / đóng; hạn chung chưa đặt / chưa qua / đã qua |
| `access_code` | tham số | mã hoặc `None` | `None`; mã có loại bài riêng; mã không có loại bài riêng |
| `instance` | tham số | `Submission` hoặc `None` | `None` / chưa lưu; đã lưu ở `SUBMITTED`; đã lưu ở trạng thái khác |
| loại bài | DB | — | yêu cầu / không yêu cầu mã; hạn riêng chưa qua / đã qua / chưa đặt |

**Output**: `(QuerySet loại bài, giới hạn bởi mã)`

| Điều kiện | Kết quả |
|---|---|
| Bài đã lưu, không ở `SUBMITTED` hoặc CfP đóng | `(chỉ loại hiện tại, False)` |
| Mã có loại bài riêng | `(các loại của mã, True)` |
| Mã không có loại bài riêng | `(các loại không yêu cầu mã, False)` |
| Không mã, hạn chung chưa đặt / chưa qua | `(loại không yêu cầu mã, trừ loại đã qua hạn riêng, False)` |
| Không mã, hạn chung đã qua | `(loại không yêu cầu mã còn hạn riêng, False)` |
| — Bài đã lưu | Luôn kèm loại hiện tại |
