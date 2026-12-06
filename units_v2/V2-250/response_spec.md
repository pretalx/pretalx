# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-250` (`get_language_from_user`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/middleware/locale.py`

Dưới đây là đặc tả Input / Output của unit `get_language_from_user` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-250 `get_language_from_user`
`common/middleware/locale.py:41-43` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.user.is_authenticated` | thuộc tính `request.user` | `bool` | `True` (đã đăng nhập) hoặc `False` (ẩn danh) |
| `request.user.locale` | thuộc tính `request.user` | `str \| None` | mã ngôn ngữ người dùng (vd: `"en"`, `"de"`, `"xx"`, `""`, `None`) |
| `supported` | tham số | `Collection[str]` | danh sách/tập mã ngôn ngữ được hỗ trợ (không rỗng hoặc rỗng) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.user.is_authenticated` là `True` | Trả về kết quả của `validate_language(request.user.locale, supported)` (mã ngôn ngữ hợp lệ nếu thuộc `supported`, ngược lại `None`) |
| `request.user.is_authenticated` là `False` | Không gọi `validate_language`, trả về `None` |
