### V2-056 `EventPluginSignal.send`
`common/signals.py:60-89` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sender` | tham số | `Event`, rỗng, hoặc kiểu khác | — |
| các receiver đã kết nối | self | list | rỗng; sender đã ghi nhận là không có receiver; có |
| trạng thái hoạt động của mỗi receiver | — | bool | theo U105 |
| `**named` | tham số | dict | truyền cho receiver |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `sender` khác rỗng và không phải `Event` | `ValueError("Sender needs to be an event.")` |
| Không có receiver | `[]` |
| Còn lại | List `(receiver, phản hồi)` của các receiver đang hoạt động, sắp theo tên module rồi tên hàm |
