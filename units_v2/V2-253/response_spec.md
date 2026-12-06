# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-253` (`drop_sensitive_keys`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/models/mixins.py`

Dưới đây là đặc tả Input / Output của unit `drop_sensitive_keys` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-253 `drop_sensitive_keys`
`common/models/mixins.py:29-36` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | bất kỳ | không phải dict (kể cả list); dict rỗng; dict có khóa nhạy cảm (theo `is_sensitive_key`); dict lồng nhau |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không phải dict | Trả nguyên `data` (list không được lọc bên trong) |
| Dict | Dict mới bỏ mọi khóa nhạy cảm; giá trị là dict được lọc đệ quy |
