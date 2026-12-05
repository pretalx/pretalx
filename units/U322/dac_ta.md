### U322 `EventStartpage.access_code`
`cfp/views/event.py:49-56` · thuộc tính (cached, đưa vào context) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `?access_code=` | request (GET) | str | không có / rỗng; khớp một mã của sự kiện (không phân biệt hoa thường); không khớp |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có tham số | `None` |
| Có mã của sự kiện khớp | Mã truy cập đó (mã đầu tiên nếu có nhiều mã khớp) |
| Không có mã nào khớp | `None` |

**Tùy chọn**
- Ghi chú: thuộc tính không kiểm tra mã còn hiệu lực hay không.
