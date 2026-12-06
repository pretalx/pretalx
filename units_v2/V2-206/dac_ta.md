### V2-206 `SpeakerList.get_queryset`
`agenda/views/speaker.py:39-54` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.event` | thuộc tính `self.request` | `Event` | sự kiện hiện tại truyền vào `speakers_for_event` và `talks_for_event` |
| `self.request.GET.get("q")` | thuộc tính `self.request` | `str \| None` | không có hoặc chuỗi rỗng `""`; hoặc chuỗi tìm kiếm khác rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.request.GET.get("q")` không có hoặc rỗng | Trả về queryset từ `speakers_for_event(event).order_by(Lower("effective_name")).prefetch_related(Prefetch("submissions", queryset=talks_for_event(event), to_attr="visible_talks"))` (không gọi `.filter`) |
| `self.request.GET.get("q")` khác rỗng (`query`) | Gọi thêm `.filter(effective_name__icontains=query)` trên queryset trên và trả về kết quả |
