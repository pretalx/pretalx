### V2-306 `WriteSessionMailForm.speaker_only_recipients`
`mail/interfaces/forms/compose.py:142-147` · thuộc tính (`@property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.cleaned_data` | thuộc tính `self` (có thể vắng mặt) | `dict \| None` | không tồn tại / `None` / `{}`; hoặc dict chứa `"speakers"` (rỗng / không rỗng) và `"submissions"` (rỗng / không rỗng) |
| `self.has_filters` | thuộc tính `self` | `bool` | `False`; `True` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `cleaned_data` không tồn tại / falsy hoặc `cleaned_data.get("speakers")` falsy | Trả về `False` |
| `cleaned_data.get("speakers")` truthy và (`cleaned_data.get("submissions")` truthy hoặc `self.has_filters` là `True`) | Trả về `False` |
| `cleaned_data.get("speakers")` truthy và `cleaned_data.get("submissions")` falsy và `self.has_filters` là `False` | Trả về `True` |
