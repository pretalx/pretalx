### V2-331 `AccessCodeView.get_form_kwargs`
`orga/views/cfp.py:776-783` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.GET.get("track")` | thuộc tính `self.request` | `str \| None` | vắng mặt (`None`), chuỗi rỗng `""`, khóa chính khớp track thuộc event, hoặc khóa chính không tồn tại |
| `self.request.event.tracks` | thuộc tính `self.request` | `QuerySet` | tập các `Track` thuộc event hiện tại |
| `super().get_form_kwargs()` | lớp cha | `dict` | dict chưa có key `"initial"` hoặc đã có key `"initial"` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `GET["track"]` truthy và `event.tracks.filter(pk=track).first()` tìm thấy `track` | Gán `kwargs["initial"]["tracks"] = [track]` (tạo `kwargs["initial"] = {}` nếu chưa có) và trả về `kwargs` |
| `GET["track"]` vắng mặt/rỗng hoặc không tìm thấy track tương ứng trong `event.tracks` | Không thay đổi `kwargs`, trả về nguyên `kwargs` từ `super().get_form_kwargs()` |
