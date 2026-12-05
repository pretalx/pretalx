### U389 `TalkSlot.frab_slug`
`schedule/models/slot.py:232-241` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tiêu đề bài | DB | str | có ký tự Latin / có dấu; chỉ ký tự không ASCII hoặc ký tự đặc biệt |
| slug sự kiện, pk bài, hậu tố slot | DB | — | — |

**Output**: str

| Điều kiện | Kết quả |
|---|---|
| Tiêu đề sau khi làm sạch (khoảng trắng → `-`, chữ thường, bỏ dấu / ký tự không hợp lệ, bỏ `-` hai đầu) khác rỗng | `<slug>-<pk><hậu tố>-<tiêu đề>` |
| Rỗng | `<slug>-<pk><hậu tố>` |
