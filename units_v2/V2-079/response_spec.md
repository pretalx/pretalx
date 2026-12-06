# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-079` (`validate_key`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/text/css.py`

Dưới đây là đặc tả Input / Output của unit `validate_key` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-079 `validate_key`
`common/text/css.py:112-130` · hàm · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `key` | tham số | str | thuộc danh sách thuộc tính CSS cho phép; bắt đầu bằng `background` / `border` / `margin` / `padding`; khác |
| `style[key]` | tham số | str | các giá trị cách nhau bằng dấu cách: từ khóa cho phép; khớp mẫu giá trị hợp lệ; không hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Thuộc tính cho phép | Không lỗi |
| Họ `background` / `border` / `margin` / `padding`, mọi giá trị hợp lệ | Không lỗi |
| Họ trên, có giá trị không hợp lệ | `ValidationError` "“<value>” is not allowed as attribute of “<key>”" |
| Thuộc tính khác | `ValidationError` "You are not allowed to include “<key>” keys in your CSS." |
