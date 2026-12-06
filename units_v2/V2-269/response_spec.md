# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-269` (`EmailAlternativeString.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/text/formatting.py`

Dưới đây là đặc tả Input / Output của unit `EmailAlternativeString.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-269 `EmailAlternativeString.__init__`
`common/text/formatting.py:52-60` · hàm khởi tạo (`__init__`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `plain` | tham số | str | chuỗi `str` hợp lệ (bao gồm chuỗi rỗng); kiểu khác `str` (không hợp lệ) |
| `html` | tham số | str | chuỗi `str` hợp lệ (bao gồm chuỗi rỗng); kiểu khác `str` (không hợp lệ) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cả `plain` và `html` đều là `str` | Gán `self.plain = plain`, `self.html = html` (không lỗi) |
| `plain` hoặc `html` không phải `str` | Ném `TypeError` với thông báo chứa tên kiểu của `plain` và `html` |
