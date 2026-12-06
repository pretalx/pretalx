# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-353` (`SubmissionContent.object`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/submission.py`

Dưới đây là đặc tả Input / Output của unit `SubmissionContent.object` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-353 `SubmissionContent.object`
`orga/views/submission.py:543-551` · thuộc tính (`@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.kwargs.get("code")` | trạng thái `self` | `str \| None` | mã bài nộp tồn tại trong `self.get_queryset()`, không tồn tại, hoặc `None` |
| `self.get_queryset()` | phương thức của `self` | `QuerySet` | tập bài nộp tìm kiếm bởi `get_object_or_404(..., code__iexact=...)` |
| `self.request.path` | trạng thái `self.request` | `str` | đường dẫn sau `rstrip("/")` kết thúc bằng `"/new"` (vd `"/orga/event/e/submissions/new/"`) hoặc không kết thúc bằng `"/new"` (vd `"/orga/event/e/submissions/NOPE/"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `get_object_or_404` tìm thấy đối tượng | Trả về đối tượng bài nộp tìm được |
| `get_object_or_404` ném `Http404` và `self.request.path.rstrip("/").endswith("/new")` đúng | Trả về `None` |
| `get_object_or_404` ném `Http404` và `self.request.path.rstrip("/").endswith("/new")` sai | Trả về chính đối tượng ngoại lệ `Http404` (`not_found`) (không ném lại ngoại lệ) |
