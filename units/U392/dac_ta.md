### U392 `propagate_default_duration`
`submission/domain/submission_type.py:9-13` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài của `submission_type` | DB | list | không có bài thiếu thời lượng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bài thiếu thời lượng | Không làm gì |
| Có | Cập nhật thời lượng (slot) của từng bài theo loại bài |
