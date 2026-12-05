### U399 `can_be_removed`
`submission/rules.py:84-90` · predicate · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `obj` | tham số | `Submission` hoặc falsy | falsy; trạng thái `DRAFT`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `obj` falsy | Chính `obj` |
| Không phải `DRAFT` | `True` |
| `DRAFT` | `False` |
