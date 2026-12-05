### U133 `_remap_filter`
`common/receivers.py:65-83` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `param` | tham số | str | `track`; `submission_type`; `tags`; bắt đầu tiền tố câu hỏi; khác |
| `values` | tham số | list | — |
| các bảng ánh xạ id cũ → id mới | tham số | dict | câu hỏi có / không ánh xạ được; câu hỏi có / không có bảng lựa chọn |

**Output**: cặp `(tham số mới, giá trị mới)`; giá trị luôn được đổi sang chuỗi

| Điều kiện | Kết quả |
|---|---|
| `track` / `submission_type` / `tags` | Giữ tên tham số; giá trị được ánh xạ theo bảng tương ứng |
| Tham số câu hỏi không ánh xạ được | `(None, [])` |
| Câu hỏi ánh xạ được, không có bảng lựa chọn | Tham số mới; giữ giá trị |
| Câu hỏi ánh xạ được, có bảng lựa chọn | Tham số mới; giá trị lựa chọn được ánh xạ |
| Tham số khác | Giữ nguyên tham số và giá trị |
