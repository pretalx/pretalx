# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-148` (`load_img`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/image.py`

Dưới đây là đặc tả Input / Output của unit `load_img` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-148 `load_img`
`common/image.py:106-121` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `image` | tham số | đường dẫn / file-like / đối tượng ảnh | ảnh mở được qua `_open_image(image)` với `mode` là `"RGB"`, `"RGBA"`, `"P"` (có/không `"transparency"` trong `info`), `"LA"`/`"la"`, `"PA"`/`"pa"`, hoặc mode khác (`"L"`, `"CMYK"`, ...); hoặc dữ liệu không phải ảnh khiến `_open_image` ném `PIL.Image.UnidentifiedImageError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `_open_image(image)` ném `PIL.Image.UnidentifiedImageError` | Trả về `None` |
| `(img.mode == "P" and "transparency" in img.info)` hoặc `img.mode.lower() in ("la", "pa")` | Chuyển ảnh sang `"RGBA"` bằng `img.convert("RGBA")` và trả về |
| `img.mode` không thuộc `("RGB", "RGBA")` (và không thỏa điều kiện trên) | Chuyển ảnh sang `"RGB"` bằng `img.convert("RGB")` và trả về |
| `img.mode` là `"RGB"` hoặc `"RGBA"` | Giữ nguyên đối tượng ảnh, không gọi `convert`, trả về `img` |
