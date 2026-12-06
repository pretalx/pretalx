# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-107` (`copy_table_exports`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/receivers.py`

Dưới đây là đặc tả Input / Output của unit `copy_table_exports` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-107 `copy_table_exports`
`common/receivers.py:111-148` · hàm (signal receiver) · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `sender` | tham số | Event | sự kiện đích nhận các `TableExport` được sao chép |
| `other` | tham số | str | slug sự kiện nguồn (tồn tại hoặc không tồn tại trong `Event.objects`, so khớp không phân biệt hoa thường) |
| `question_map` | tham số | dict | ánh xạ câu hỏi cũ → mới |
| `track_map` | tham số | dict | ánh xạ track cũ → mới |
| `submission_type_map` | tham số | dict | ánh xạ loại bài cũ → mới |
| `tag_map` | tham số | dict | ánh xạ tag cũ → mới |
| `score_category_map` | tham số | dict | ánh xạ nhóm điểm cũ → mới |
| `TableExport.objects.filter(event=source)` | CSDL / ORM | list[TableExport] | 0, 1 hoặc nhiều bản ghi export (có `columns`, `ordering`, `filters` có thể là `None` hoặc có dữ liệu) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm thấy `source` theo `slug__iexact=other` | Trả về `None` ngay, không truy vấn `TableExport`, không gọi `save()` |
| `source` tồn tại nhưng không có `TableExport` nào | Trả về `None` ngay, không gọi `_option_map` và `save()` |
| `source` có `n >= 1` `TableExport` | Gọi `_option_map(question_map)` 1 lần; với từng `export`: đặt `export.pk = None`, `export.event = sender`, remap `columns` và `ordering` bằng `remap_columns(..., question_map, score_category_map)` (mặc định `[]` nếu falsy), remap `filters` bằng `remap_filters(..., track_map, submission_type_map, tag_map, question_map, option_map)` (mặc định `{}` nếu falsy), rồi gọi `export.save()` |
