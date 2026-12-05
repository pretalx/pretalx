### V2-296 `clean_cached_files`
`event/receivers.py:31-37` · hàm (signal receiver) · V(G)=2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sender`, `**kwargs` | tham số signal | `Any` | đối tượng gửi tín hiệu `periodic_task` (thường `None`) |
| `CachedFile` hết hạn | trạng thái CSDL (`CachedFile.objects.filter(expires__lt=now())`) | `Iterable[CachedFile]` | rỗng (0 bản ghi) hoặc có 1 hay nhiều bản ghi `CachedFile` có `expires < now()` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có `CachedFile` hết hạn (0 bản ghi) | Không gọi `delete()`, trả về `None` |
| Có >= 1 `CachedFile` hết hạn | Gọi `cf.delete()` cho từng bản ghi hết hạn, trả về `None` |
