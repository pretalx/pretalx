# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-175` (`QuestionView.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/cfp.py`

Dưới đây là đặc tả Input / Output của unit `QuestionView.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-175 `QuestionView.post`
`orga/views/cfp.py:464-473` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.POST["order"]` | tham số `request` | `str \| None` | chuỗi danh sách `pk` cách nhau bởi `,` (các `pk` tồn tại trong `self.object.options`); thiếu key / chuỗi rỗng `""`; chứa `pk` không tồn tại |
| `self.object.options` | thuộc tính `self` | QuerySet/Manager | tập các đối tượng `AnswerOption` thuộc câu hỏi hiện tại |
| `*args, **kwargs` | tham số | `tuple, dict` | đối số chuyển tiếp sang `self.get(request, *args, **kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.POST.get("order")` là `None` hoặc `""` | Trả về `HttpResponseBadRequest("Missing order parameter")` (HTTP 400) |
| `order` chứa `pk` không tồn tại trong `self.object.options` | Ném ngoại lệ `Http404` (từ `get_object_or_404`) |
| `order` hợp lệ gồm các `pk` tồn tại | Cập nhật `option.position = index` (từ `0`), gọi `option.save(update_fields=["position"])` cho từng option và trả về kết quả của `self.get(request, *args, **kwargs)` |
