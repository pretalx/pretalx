### U304 `redeem_access_code`
`submission/domain/access_code.py:23-36` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `access_code` | tham số | `SubmitterAccessCode` | còn trong DB và còn lượt; hết lượt / hết hạn; đã bị xóa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không còn trong DB hoặc không còn hợp lệ | `SubmissionError` "This access code can no longer be used." |
| Còn lại | Số lần dùng tăng 1 (khóa dòng, cập nhật nguyên tử); đối tượng truyền vào được làm mới |
