### V2-184 `filter_by_accepted_role`
`person/domain/queries/profile.py:155-164` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `qs` | tham số | QuerySet | QuerySet đã annotate `accepted_submission_count`, hỗ trợ phương thức `.filter(...)` |
| `role` | tham số | `str \| None` | `"speaker"`; `"submitter"`; các giá trị khác (`""`, `None`, `"all"`, ...) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `role == "speaker"` | Trả về `qs.filter(accepted_submission_count__gt=0)` |
| `role == "submitter"` | Trả về `qs.filter(accepted_submission_count=0)` |
| `role` là giá trị khác | Trả về nguyên `qs` không gọi `.filter(...)` |
