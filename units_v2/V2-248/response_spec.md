# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-248` (`prompt_nonempty`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/management/commands/init.py`

Dưới đây là đặc tả Input / Output của unit `prompt_nonempty` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-248 `prompt_nonempty`
`common/management/commands/init.py:29-33` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `prompt` | tham số | str | chuỗi thông báo nhắc nhập lần đầu (rỗng hoặc không rỗng) |
| dữ liệu `input()` | stdin | str (chuỗi lần nhập) | chuỗi không rỗng (có/không có khoảng trắng đầu cuối), chuỗi rỗng `""`, hoặc chuỗi chỉ gồm khoảng trắng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Lần nhập đầu sau `.strip()` không rỗng | Trả về chuỗi đã `.strip()`, không lặp `while` |
| Lần nhập đầu rỗng hoặc chỉ khoảng trắng, lần sau nhập không rỗng | Nhắc lại bằng `"This value is required, please enter some value to proceed: "` cho đến khi nhận chuỗi không rỗng rồi trả về |
