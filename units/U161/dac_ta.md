### U161 `OrgaTableMixin.get_paginate_by`
`common/views/generic.py:672-686` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.table_class` | self | lớp hoặc rỗng | có; không |
| `self._table_page_size` | self | int, rỗng, hoặc chưa đặt | chưa đặt; rỗng; có (ngoài / trong giới hạn) |
| số dòng yêu cầu trên URL | request | int hoặc rỗng | — |
| `self.paginate_by` | self | int hoặc rỗng | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có lớp bảng và chưa đặt `_table_page_size` | `None` (bảng tự phân trang) |
| Còn lại | Giá trị đầu tiên khác rỗng theo thứ tự: số dòng yêu cầu → số đã lưu (giới hạn trong khoảng cho phép) → `paginate_by` → `DEFAULT_PAGINATION` |
