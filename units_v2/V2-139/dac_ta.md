### V2-139 `FormFlowStep.get_files`
`cfp/flow/base.py:241-260` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.identifier` | thuộc tính `self` | `str` | khóa bước có mặt hoặc không có mặt trong `self.cfp_session["files"]` |
| `self.cfp_session["files"]` | thuộc tính `self` | `dict[str, dict]` | chưa có khóa `self.identifier`; khóa có dict rỗng `{}`; khóa có 1 hoặc nhiều mục `{field: {"tmp_name": ..., ...}}`; mục thiếu `"tmp_name"` |
| `self.file_storage.open(tmp_name)` | thuộc tính `self` | callable | mở file tạm thành công (trả về file-like) hoặc ném `FileNotFoundError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có mục nào trong `saved_files` | Trả về `None`; không thay đổi `self.cfp_session["files"]` |
| Mọi mục mở thành công | Trả về `dict[str, UploadedFile]`; không ghi đè `self.cfp_session["files"][self.identifier]` và không làm mất `"tmp_name"` trong dict gốc |
| Một phần mục ném `FileNotFoundError`, phần còn lại mở được | Trả về `dict[str, UploadedFile]` chỉ gồm các mục mở được; cập nhật `self.cfp_session["files"][self.identifier]` chỉ giữ lại các khóa mở được |
| Mọi mục đều ném `FileNotFoundError` | Trả về `None`; cập nhật `self.cfp_session["files"][self.identifier]` thành `{}` |
| Mục trong `saved_files` thiếu khóa `"tmp_name"` | Ném `KeyError` |
