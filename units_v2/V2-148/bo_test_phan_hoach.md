# V2-148 · `load_img` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/image.py` (dòng 106–121)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_148_load_img.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``image` (qua `_open_image`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `image` (qua `_open_image`) | P1: `mode` là `"RGB"` hoặc `"RGBA"` → giữ nguyên; P2: `mode == "P"` có `"transparency"` trong `info` → chuyển `"RGBA"`; P3: `mode.lower() in ("la", "pa")` → chuyển `"RGBA"`; P4: `mode` khác (`"L"`, `"CMYK"`, `"P"` không có `"transparency"`) → chuyển `"RGB"` | P5: không phải ảnh hợp lệ (`UnidentifiedImageError`) → trả về `None` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-148-BB-01 | `image`: P5 (`UnidentifiedImageError`) | `_open_image` ném `PIL.Image.UnidentifiedImageError` | `load_img(bad_input)` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-148-BB-02 | `image`: P1 (`mode="RGB"`) | `_open_image` trả về ảnh `mode="RGB"` | `load_img(img_in)` | Trả về đúng đối tượng ảnh gốc, không gọi `convert` | Đúng như kết quả mong đợi | Pass |
| V2-148-BB-03 | `image`: P1 (`mode="RGBA"`) | `_open_image` trả về ảnh `mode="RGBA"` | `load_img(img_in)` | Trả về đúng đối tượng ảnh gốc, không gọi `convert` | Đúng như kết quả mong đợi | Pass |
| V2-148-BB-04 | `image`: P2 (`mode="P"`, có `"transparency"`) | `_open_image` trả về ảnh `mode="P"`, `info={"transparency": 0}` | `load_img(img_in)` | Gọi `convert("RGBA")` và trả về ảnh mới | Đúng như kết quả mong đợi | Pass |
| V2-148-BB-05 | `image`: P3 (`mode="LA"` / `"PA"`) | `_open_image` trả về ảnh `mode="LA"` | `load_img(img_in)` | Gọi `convert("RGBA")` và trả về ảnh mới | Đúng như kết quả mong đợi | Pass |
| V2-148-BB-06 | `image`: P4 (`mode="L"`, `"P"` không `"transparency"`) | `_open_image` trả về ảnh `mode="L"` | `load_img(img_in)` | Gọi `convert("RGB")` và trả về ảnh mới | Đúng như kết quả mong đợi | Pass |
