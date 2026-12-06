# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-068` (`get_line_parts`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/views/ascii.py`

Dưới đây là đặc tả Input / Output của unit `get_line_parts` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-068 `get_line_parts`
`agenda/views/ascii.py:111-124` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start1`, `end1`, `run1` | tham số | slot hoặc `None` | có bài bắt đầu / kết thúc / đang chạy ở phòng trái; `None` |
| `start2`, `end2`, `run2` | tham số | slot hoặc `None` | tương tự cho phòng phải |
| `fill_char` | tham số | str 1 ký tự | `"-"` hoặc `" "` |

**Output**

Kết quả là danh sách gồm đúng một ký tự nối giữa hai phòng. Thứ tự ưu tiên từ trên xuống.

| Điều kiện | Kết quả |
|---|---|
| `run1` có và (`start2` hoặc `end2` có) | `["├"]` |
| `run2` có và (`start1` hoặc `end1` có) | `["┤"]` |
| Có ít nhất một trong `start1`, `start2`, `end1`, `end2` | Ký tự giao nhau tương ứng với tổ hợp các điểm đầu/cuối đó |
| `run1` hoặc `run2` có | `["│"]` (ký tự dọc) |
| Tất cả rỗng | `[fill_char]` |
