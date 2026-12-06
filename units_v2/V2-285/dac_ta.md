### V2-285 `LargeResultSetPage.end_index`
`common/views/pagination.py:28-31` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.object_list` | thuộc tính `self` | list / Sequence | danh sách rỗng (`len == 0`); danh sách có ít nhất 1 phần tử (`len >= 1`) |
| `self.start_index()` | phương thức `self` | int | chỉ số 1-based của phần tử đầu trang (`>= 1`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `len(self.object_list) == 0` | Trả về `0` |
| `len(self.object_list) >= 1` | Trả về `self.start_index() + len(self.object_list) - 1` |
