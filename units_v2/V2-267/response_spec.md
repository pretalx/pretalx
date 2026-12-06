# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-267` (`resolve_choices`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/templatetags/history.py`

Dưới đây là đặc tả Input / Output của unit `resolve_choices` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-267 `resolve_choices`
`common/templatetags/history.py:27-30` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `choices` | tham số | dict | ánh xạ giá trị → nhãn (rỗng hoặc có phần tử) |
| `value` | tham số | list \| tuple \| Any | `list`/`tuple` (rỗng, 1 phần tử, nhiều phần tử); hoặc giá trị đơn (`str`, `int`, `None`, ...) có/không tồn tại trong `choices` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value` là `list` hoặc `tuple` | Trả về chuỗi nối bởi `", "` của `str(choices.get(item, item))` cho từng phần tử (`""` nếu rỗng) |
| `value` không phải `list`/`tuple`, có trong `choices` | Trả về `choices[value]` |
| `value` không phải `list`/`tuple`, không có trong `choices` | Trả về chính `value` |
