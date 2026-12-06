# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-032` (`PretalxTable.configure`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/table.py`

Dưới đây là đặc tả Input / Output của unit `PretalxTable.configure` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-032 `PretalxTable.configure`
`common/tables/table.py:530-578` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| header `HX-Pretalx-Print` | request | str | có; không |
| tham số `print` | request | list tên cột | rỗng; có tên hợp lệ / không |
| người dùng | request | `User` | đã đăng nhập; ẩn danh |
| tham số thứ tự trên URL | request | list | không có; có (hợp lệ / không) |
| tùy chọn đã lưu: thứ tự, cột, số dòng | DB | — | có; không; thứ tự chứa cột đã bị xóa |
| `self.default_columns` | self | list | — |

**Output**: số dòng mỗi trang (`page_size`) hoặc `None`, kèm thay đổi trạng thái

| Điều kiện | Kết quả |
|---|---|
| Ẩn danh | Không đọc / lưu tùy chọn; trả `None` |
| Đăng nhập, có thứ tự trên URL | Gộp với thứ tự đã lưu (U092), lọc hợp lệ (U186); nếu còn hợp lệ thì lưu lại vào tùy chọn |
| Đăng nhập, không có thứ tự trên URL | Dùng thứ tự đã lưu sau khi lọc hợp lệ |
| Đăng nhập | Trả `page_size` đã lưu (có thể `None`) |
| Có header in và tham số `print` hợp lệ | Cột hiển thị = các cột in đó |
| Còn lại | Cột = cột đã lưu, không có thì cột mặc định |
| Có thứ tự hợp lệ | Dữ liệu được sắp theo thứ tự đó (U033); `_order_by` cập nhật; `_ordering_applied` = True |
