# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-116` (`collect_signal`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/context_processors.py`

Dưới đây là đặc tả Input / Output của unit `collect_signal` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-116 `collect_signal`
`orga/context_processors.py:13-20` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `signal` | tham số | đối tượng có `send_robust(**kwargs)` | `send_robust(**kwargs)` trả về danh sách cặp `(_, response)` trong đó `response` là: `list` (chứa giá trị thường và/hoặc `Exception`), giá trị đơn không phải `Exception`, hoặc `Exception` đơn lẻ; hoặc danh sách rỗng `[]` |
| `kwargs` | tham số | `dict` | từ điển đối số truyền vào `signal.send_robust(**kwargs)` (rỗng `{}` hoặc có khóa/giá trị); giá trị không phải mapping → `TypeError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `signal.send_robust(**kwargs)` trả về `[]` | `[]` |
| `response` là `list` | Thêm mọi phần tử `r` không phải `Exception` vào danh sách kết quả (trải phẳng 1 cấp) |
| `response` không phải `list` và không phải `Exception` | Thêm `response` vào danh sách kết quả |
| `response` là `Exception` | Bỏ qua, không thêm vào kết quả |
| `kwargs` không phải mapping | Ném `TypeError` |
