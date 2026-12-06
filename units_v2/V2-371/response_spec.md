# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-371` (`User.delete_files`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/models/user.py`

Dưới đây là đặc tả Input / Output của unit `User.delete_files` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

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
