# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-237` (`CssField.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/fields.py`

Dưới đây là đặc tả Input / Output của unit `CssField.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-237 `CssField.clean`
`common/forms/fields.py:214-220` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | cặp (file tải lên, văn bản CSS) | — |
| cần kiểm tra bổ sung | self (đặt trong lúc làm sạch) | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Quá trình làm sạch đánh dấu cần kiểm tra bổ sung | Chạy `validate` và các validator của trường trên giá trị đã làm sạch; lỗi thì ném `ValidationError` |
| Không cần kiểm tra bổ sung | Bỏ qua bước đó |
| Không có lỗi | Trả về giá trị đã làm sạch |
