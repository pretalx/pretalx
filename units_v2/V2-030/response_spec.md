# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-030` (`ActionsColumn.render`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/columns.py`

Dưới đây là đặc tả Input / Output của unit `ActionsColumn.render` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-030 `ActionsColumn.render`
`common/tables/columns.py:376-418` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.actions` | self | list | rỗng; có |
| `record.pk` | tham số | int hoặc rỗng | rỗng; có |
| người dùng | `table.user` hoặc request | `User` hoặc rỗng | quyết định thao tác nào hiển thị |
| mỗi thao tác hiển thị | self | dict | `destructive`; `as_button` (mặc định True); `in_menu` (mặc định True); có / không `label`, `title` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có thao tác hoặc bản ghi không có `pk` | `""` |
| Thao tác `destructive` | Vào nhóm mục nguy hiểm của menu (văn bản = nhãn hoặc tiêu đề); không thành nút |
| Thao tác `as_button` | Thêm nút (U154) |
| Thao tác `in_menu` có tiêu đề hoặc nhãn | Thêm mục menu |
| Có mục menu hoặc mục nguy hiểm | Thêm menu thả xuống (biểu tượng `…`); có `<hr>` ngăn khi có cả hai nhóm |
| Luôn luôn (khi qua dòng đầu) | HTML an toàn `<div class="action-column">` chứa các nút rồi menu; rỗng bên trong nếu không có thao tác hiển thị |
