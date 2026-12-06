### V2-266 `PretalxTable.configure_export`
`common/tables/table.py:263-271` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `columns` | tham số | list[str] \| None | danh sách cột không rỗng; rỗng `[]` hoặc `None` (dùng `self.default_export_columns`) |
| `ordering` | tham số | Iterable[str] \| None | `None` / `[]`; danh sách ordering hợp lệ sau `_validate_ordering`; danh sách ordering bị `_validate_ordering` lọc hết thành `[]` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi trường hợp | Đặt `self.for_export = True`, gọi `self._set_columns(columns or self.default_export_columns)`, gọi `self._prefetch_column_data()`, gọi `self._validate_ordering(list(ordering or []))` |
| `ordering` sau khi validate không rỗng | Cập nhật `self.data.data = self._apply_ordering(self.data.data, ordering)`, đặt `self._order_by = OrderByTuple(ordering)` và `self._ordering_applied = True` |
| `ordering` sau khi validate rỗng | Không gọi `self._apply_ordering`, không thay đổi `self.data.data`, `_order_by`, `_ordering_applied` |
