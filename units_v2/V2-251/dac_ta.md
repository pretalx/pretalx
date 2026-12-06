### V2-251 `ActivityLog.detail_url`
`common/models/log.py:106-112` · thuộc tính (`@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | thuộc tính `self` | `Event \| None` | đối tượng sự kiện có thuộc tính `slug`, hoặc `None` |
| `self.pk` | thuộc tính `self` | `int` | khóa chính của bản ghi `ActivityLog` (số nguyên dương) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.event` truthy (có sự kiện) | `reverse("orga:event.history.detail", kwargs={"event": self.event.slug, "pk": self.pk})` |
| `self.event` falsy (`None`) | `reverse("orga:admin.log.detail", kwargs={"pk": self.pk})` |
