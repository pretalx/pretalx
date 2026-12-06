### V2-371 `User.delete_files`
`person/models/user.py:262-265` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.pictures.all()` | trạng thái `self` | iterable[ProfilePicture] | danh sách rỗng (0 ảnh); danh sách có ≥ 1 ảnh (mỗi ảnh có phương thức `delete()`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.pictures.all()` rỗng (0 phần tử) | Không gọi `picture.delete()`, gọi và trả về kết quả của `super().delete_files()` |
| `self.pictures.all()` có n ≥ 1 phần tử | Gọi `picture.delete()` lần lượt trên tất cả n phần tử, sau đó gọi và trả về kết quả của `super().delete_files()` |
