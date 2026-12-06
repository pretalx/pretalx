### V2-254 `LogMixin.delete`
`common/models/mixins.py:181-192` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `skip_log` | tham số | bool | True; False |
| `log_kwargs` | tham số | dict hoặc `None` | — |
| `self.log_parent` | self | đối tượng hoặc rỗng | rỗng; có nhưng không có `log_action`; có `log_action` |
| `self.log_prefix` | self | str hoặc rỗng | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Đối tượng bị xóa; trả kết quả xóa của Django |
| Không `skip_log`, có cha có `log_action`, có tiền tố | Cha ghi nhật ký `"<tiền tố>.delete"` với `log_kwargs` (hoặc `{}`) |
| Còn lại | Không ghi nhật ký |
