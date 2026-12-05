# Bộ kiểm thử Hộp đen hợp nhất — V2-148 (`load_img`)

- **File nguồn:** `src/pretalx/common/image.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_148_load_img.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `image (qua _open_image)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `image (qua _open_image)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: mode là "RGB" hoặc "RGBA" → giữ nguyên; P2: mode == "P" có "transparency" trong info → chuyển "RGBA"; P3: mode.lower() in ("la", "pa") → chuyển "RGBA"; P4: mode khác ("L", "CMYK", "P" không có "transparency") → chuyển "RGB" | P5: không phải ảnh hợp lệ (UnidentifiedImageError) → trả về None | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-148-BB-01` | Phân hoạch | image: P5 (UnidentifiedImageError) | _open_image ném PIL.Image.UnidentifiedImageError | load_img(bad_input) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-02` | Phân hoạch | image: P1 (mode="RGB") | _open_image trả về ảnh mode="RGB" | load_img(img_in) | Trả về đúng đối tượng ảnh gốc; không gọi convert | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-03` | Phân hoạch | image: P1 (mode="RGBA") | _open_image trả về ảnh mode="RGBA" | load_img(img_in) | Trả về đúng đối tượng ảnh gốc; không gọi convert | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-04` | Phân hoạch | image: P2 (mode="P", có "transparency") | _open_image trả về ảnh mode="P", info={"transparency": 0} | load_img(img_in) | Gọi convert("RGBA") và trả về ảnh mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-05` | Phân hoạch | image: P3 (mode="LA") | _open_image trả về ảnh mode="LA" | load_img(img_in) | Gọi convert("RGBA") và trả về ảnh mới | Đúng như kết quả mong đợi | **Pass** |
| `V2-148-BB-06` | Phân hoạch | image: P4 (mode="L") | _open_image trả về ảnh mode="L" | load_img(img_in) | Gọi convert("RGB") và trả về ảnh mới | Đúng như kết quả mong đợi | **Pass** |
