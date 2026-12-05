### U342 `_channel_luminance`
`common/ui.py:112-113` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `c` | tham số | float | [0, 1]; biên 0.03928 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `c` ≤ 0.03928 | `c / 12.92` |
| `c` > 0.03928 | `((c + 0.055) / 1.055) ** 2.4` |
