### U105 `EventPluginSignal._is_active`
`common/signals.py:39-58` · phương thức tĩnh · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sender` | tham số | `Event` hoặc rỗng | rỗng; sự kiện không bật plugin; sự kiện có danh sách plugin |
| module của `receiver` | tham số | str | thuộc `CORE_MODULES`; thuộc ứng dụng plugin đã đăng ký (ở cấp module bất kỳ); không thuộc ứng dụng nào |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Receiver thuộc module lõi | `True` |
| Có sự kiện nhưng không bật plugin nào | `False` |
| Có sự kiện, tìm được ứng dụng của receiver và ứng dụng nằm trong plugin của sự kiện | `True` |
| Có sự kiện, ứng dụng không trong danh sách hoặc không tìm được | Giá trị falsy |
| Không có sự kiện | `False` |
