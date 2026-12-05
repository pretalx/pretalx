### U220 `search_submissions`
`submission/domain/queries/submission.py:91-116` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `qs` | tham số | QuerySet bài | — |
| `query` | tham số | str | rỗng; có |
| `can_view_speakers` | tham số | bool | True; False |
| `fulltext` | tham số | bool | False; True |

**Output**: QuerySet

| Điều kiện | Kết quả |
|---|---|
| `query` rỗng | `qs` nguyên vẹn |
| Không được xem diễn giả | Tìm trên giá trị đã ẩn danh của các trường |
| Còn lại | Bài có trường chứa `query` hoặc có diễn giả khớp (không tìm theo email) |
| — Trường tìm | Mã, tiêu đề; thêm mô tả, tóm tắt, ghi chú, ghi chú nội bộ nếu `fulltext` |
