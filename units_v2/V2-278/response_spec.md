# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-278` (`OrgaTableMixin.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `OrgaTableMixin.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-278 `OrgaTableMixin.get_context_data`
`common/views/generic.py:744-754` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `**kwargs` | tham số | dict | các tham số từ khóa chuyển tiếp cho `super().get_context_data(**kwargs)` |
| `context["table"]` | kết quả trả về từ `super().get_context_data(**kwargs)` | Table \| None | đối tượng `table` có thuộc tính `page` khác `None` (cùng `paginator` và `page.has_other_pages()`); `table` không có thuộc tính `page`; `table.page` là `None`; hoặc `context` không có key `"table"` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `context.get("table")` truthy VÀ `hasattr(table, "page")` VÀ `table.page is not None` | Bổ sung `context["page_obj"] = table.page`, `context["paginator"] = table.paginator`, `context["is_paginated"] = table.page.has_other_pages()` rồi trả về `context` |
| Bất kỳ điều kiện nào ở trên sai | Trả về `context` nguyên trạng từ lớp cha (không thêm `page_obj`, `paginator`, `is_paginated`) |
