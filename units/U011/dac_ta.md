### U011 `TableExportForm.__init__`
`common/forms/exports.py:27-105` · phương thức (khởi tạo) · CC 24

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event`, `user`, `table_class` | tham số | — | — |
| `table` | tham số | bảng hoặc `None` | `None` (tự dựng bảng); bảng đang hiển thị |
| `require_name` | tham số | bool | True; False |
| `can_save` | tham số | bool | True; False |
| `data` (form được gửi) | tham số | dict hoặc không có | không có (form trống); có, kèm / không kèm `save`, `serializer`, `filters` |
| `self.instance` | tham số | cấu hình xuất đã lưu hoặc mới | mới; đã lưu (có định dạng và tùy chọn đã lưu) |
| định dạng xuất của sự kiện | cấu hình | dict định dạng → serializer | mỗi định dạng có các trường tùy chọn riêng |

**Output** (cấu trúc của form)

| Điều kiện | Kết quả |
|---|---|
| `require_name` = False và `can_save` = True | Có thêm ô "Save export" |
| `require_name` = True, hoặc form trống, hoặc đang lưu (form được gửi có `save`) | Trường `name` bắt buộc; ngược lại không bắt buộc |
| Luôn luôn | Trường `serializer` liệt kê các định dạng xuất, mặc định là định dạng đã lưu hoặc `csv` |
| Mỗi định dạng | Thêm các trường tùy chọn `<định dạng>_<tên>`. Giá trị đã lưu hợp lệ dùng làm giá trị khởi tạo |
| Form được gửi, trường tùy chọn của định dạng không được chọn | Trường đó không bắt buộc |
| `table` = `None` hoặc form được gửi | Dựng bộ lọc; dùng giá trị mặc định của bộ lọc khi dữ liệu đến từ trang danh sách hoặc là cấu hình mới |
| Có `table` và form trống | Không dựng bộ lọc |
| Luôn luôn | Xác định cột xuất (U030), thứ tự (U184) và form chọn cột |
