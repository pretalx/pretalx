### U393 `question_scope_filters`
`submission/interfaces/filters.py:261-287` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `context` | tham số | — | — |
| sự kiện có track hoạt động | DB (khi bộ lọc được gắn) | bool | True; False |

**Output**: list 3 bộ lọc

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `role` (lựa chọn "Accepted or confirmed speakers", "Confirmed speakers"); `track`; `submission_type` (loại bài của sự kiện, không hiển thị màu) |
| — Sự kiện có track hoạt động | Lựa chọn của `track` là track của sự kiện |
| — Không | `track` không có lựa chọn |
