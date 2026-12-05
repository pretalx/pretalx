### U016 `TablePreferencesForm.__init__`
`common/forms/tables.py:25-90` · phương thức (khởi tạo) · CC 21

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `table` | tham số | bảng hoặc rỗng | rỗng; có bảng |
| các cột của bảng | tham số | dict | mỗi cột: cấu hình được / không (U230); hiển thị / ẩn; sắp xếp được / không; kiểu số / không |
| `export` | tham số | bool | True (form cho xuất dữ liệu); False |
| `selected` | tham số | list tên cột hoặc `None` | `None` (dùng trạng thái hiển thị của cột); danh sách cụ thể |
| `ordering` | tham số | list hoặc `None` | `None` (dùng thứ tự hiện tại của bảng); danh sách tên cột, có thể có tiền tố `-` |
| cột mặc định của bảng | tham số | list hoặc không có | `default_columns`; `Meta.fields`; không có |

**Output** (trạng thái của form)

| Điều kiện | Kết quả |
|---|---|
| Không có bảng | `ValueError` "No table provided to TablePreferencesForm" |
| Cột không cấu hình được | Không xuất hiện ở đâu |
| `selected` = `None` | Cột đang hiển thị vào `shown_columns`, còn lại vào `hidden_columns` |
| `selected` là danh sách | Cột có trong danh sách vào `shown_columns` (sắp theo thứ tự trong danh sách), còn lại vào `hidden_columns` |
| Luôn luôn | `hidden_columns` sắp theo thứ tự gốc của bảng; mỗi cột có `name`, `label`, `order` |
| Cột sắp xếp được | Vào `sort_choices` (sắp theo nhãn), kèm cờ `numeric` |
| `ordering` = `None` | `sort_levels` lấy từ thứ tự hiện tại của bảng |
| `ordering` là danh sách | Mỗi phần tử thành `{column, direction}`; tiền tố `-` là `desc`, không có là `asc` |
| Luôn luôn | `sort_levels` chỉ giữ cột sắp xếp được, tối đa `MAX_SORT_LEVELS` mức |
| Luôn luôn | `default_columns` = cột mặc định của bảng, nếu không có thì `Meta.fields`, nếu không có thì các cột đang hiển thị; chỉ giữ tên cột có trong form |
