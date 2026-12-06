# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-072` (`parse_attributes`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/components.py`

Dưới đây là đặc tả Input / Output của unit `parse_attributes` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-072 `parse_attributes`
`common/components.py:91-113` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `token` | tham số | token template `{% tên a=b c=d %}` | không có thuộc tính; các phần tử dạng `tên=giá_trị` |
| mỗi phần tử thuộc tính | tham số | str | đúng dạng `tên=giá_trị`; thiếu `=`; có `=` nhưng giá trị rỗng |
| `props` | tham số | tập tên thuộc tính cho phép | tên thuộc / không thuộc `props` |
| `slots` | tham số | tập tên slot, mặc định rỗng | rỗng; có |
| `parser` | tham số | parser template | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có thuộc tính | `{}` |
| Một phần tử không đúng dạng `tên=giá_trị` (thiếu `=` hoặc giá trị rỗng) | `TemplateSyntaxError` "{% tên %} takes attribute=value pairs, but got '…'." |
| Tên không thuộc `props` | `TemplateSyntaxError` "… got an unknown attribute '…'. Accepted attributes: <danh sách hoặc none>." kèm " Slots: …." nếu có slot |
| Một tên xuất hiện hai lần | `TemplateSyntaxError` "… got the attribute '…' twice." |
| Mọi thuộc tính hợp lệ | Dict tên → biểu thức template đã biên dịch từ giá trị |
