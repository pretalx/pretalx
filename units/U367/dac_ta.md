### U367 `ReviewTable._raw_score`
`orga/tables/submission.py:506-507` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | số hoặc `None` | `None`; 0; số thực (ví dụ 2.25, 2.35) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `None` | `None` |
| Còn lại | `Decimal` làm tròn 1 chữ số thập phân (0 → `Decimal("0.0")`) |
