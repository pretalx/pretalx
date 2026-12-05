# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy thiết kế bộ test cho **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 theo phương pháp **kiểm thử luồng điều khiển (CFT)**, sao cho đạt **100% độ phủ nhánh C2**, rồi viết bộ test đó thành **mã nguồn `pytest`** chạy được trong thư mục `kiemthu_tests/Unit/bo_test_c2/`.

- Dự án: **pretalx** (viết bằng Python 3.13 và Django).
- Bộ test cần **kiểm tra đúng kết quả thực tế** của hàm (dùng câu lệnh `assert` hoặc `pytest.raises(...)`), không chỉ gọi hàm cho chạy qua dòng lệnh.

---

# 2. KHÁI NIỆM

- **CFG (đồ thị luồng điều khiển)**: sơ đồ các bước chạy của hàm.
  - Mỗi **node** (đánh số `1, 2, 3, ...`) là một đoạn lệnh chạy liền nhau hoặc một chỗ rẽ nhánh; mũi tên `→` nối các node theo thứ tự thực thi từ `START` tới `EXIT`.
- **Điểm rẽ nhánh**: câu lệnh nơi chương trình chọn hướng đi theo một điều kiện: `if`, `elif`, vòng lặp `for` / `while`, `match/case`.
  - Mỗi `if` / `elif` / `while` có **2 nhánh**: điều kiện `Đúng` (đi vào thân lệnh) và điều kiện `Sai` (bỏ qua thân lệnh).
  - Mỗi vòng `for` có **2 nhánh**: `lặp` (vào thân vòng lặp) và `thoát vòng lặp` (hết phần tử để lặp).
  - Mỗi `match/case` có **2 nhánh**: `khớp` và `không khớp`.
  - Điều kiện ghép trên cùng dòng `if` như `a and b`, `a or b` được công cụ đo phủ tính là **một** điểm rẽ nhánh (gồm nhánh `Đúng` và nhánh `Sai` của cả câu lệnh `if`).
- **Độ phức tạp vòng `V(G)`**:
  - `V(G) = E − N + 2P`, với `N` là tổng số khối trong đồ thị (tính cả `START` và `EXIT`), `E` là tổng số mũi tên nối, `P` là số phần tách rời (thường bằng `1`).
  - Khi đồ thị liền mạch: `V(G) = số điểm rẽ nhánh + 1`.
- **Độ phủ C2 (phủ nhánh)**: mọi nhánh của mọi điểm rẽ nhánh mà công cụ `coverage.py` đo được đều phải được chạy qua ít nhất 1 lần.
  - `C2 = số nhánh đã chạy qua / tổng số nhánh đo được × 100%`.
  - C2 chặt hơn C1 (chỉ yêu cầu mỗi câu lệnh chạy ít nhất 1 lần). Ví dụ `if x > 0: y = 1`: chỉ cần `x > 0` là đạt 100% C1, nhưng C2 cần thêm 1 test với `x <= 0` để đi qua nhánh `Sai`.
- **Test path (đường kiểm thử)**: một đường đi hoàn chỉnh trên CFG từ `START` tới `EXIT`, ghi rõ ở mỗi điểm rẽ nhánh đi theo nhánh nào (ví dụ: `node 1 (L365): Đúng → L371`).
- **Nhánh không thể đi tới**: nhánh mà không có dữ liệu đầu vào nào làm chương trình đi vào được (ví dụ hai điều kiện mâu thuẫn nhau). Nếu gặp phải ghi rõ lý do.
- **Quy tắc kiểm thử vòng lặp**:
  - **Vòng lặp có giới hạn số lần lặp `n`** (ví dụ `for` duyệt danh sách hoặc khoảng có cận trên `n`): kiểm thử với **0, 1, 2, một số ở giữa, `n - 1`, `n`** lần lặp (thêm `n + 1` nếu đầu vào cho phép vượt cận).
  - **Vòng lặp không có giới hạn cố định** (`while` lặp tới khi thỏa điều kiện): kiểm thử **0, 1, 2** lần lặp và **mỗi cách thoát vòng lặp** (`break`, `return`, điều kiện sai) ít nhất 1 lần.
  - Số lần lặp nào không thực hiện được phải ghi rõ lý do.
- **Quy định định dạng kiểu dữ liệu khi chọn giá trị đầu vào**:
  - `int`: số nguyên chuẩn, bước nhảy `±1`.
  - `float` / `Decimal`: trình bày **2 chữ số sau dấu phẩy**, bước nhảy cận ngưỡng `±0.01` (ví dụ `2.24`, `2.25`, `2.26`).
  - `str` / `list` / `set` / `dict`: kích thước nhỏ gọn (tối đa 5 phần tử trừ khi điều kiện đường đi bắt buộc lớn hơn), bước nhảy `±1` ký tự/phần tử.
  - `date`: `YYYY-MM-DD`, bước nhảy `±1 ngày`; `datetime`: `YYYY-MM-DD HH:MM:SS` (UTC, cố định bằng `@freeze_time`), bước nhảy `±1 giây`.
  - Chỉ chọn dữ liệu trên **các biến truyền vào / thuộc tính đầu vào**, không tự sửa trực tiếp biến cục bộ bên trong hàm.
- **Trường hợp `C2 = N/A` (hàm có quyết định nằm gọn trong một biểu thức)**:
  - Trong Python, các quyết định viết gọn trong một biểu thức (`a and b`, `a or b`, `x if c else y`, hoặc `for`/`if` trong biểu thức tạo danh sách/từ điển) không tạo mũi tên rẽ nhánh giữa hai dòng lệnh nên `coverage.py` báo `0 nhánh (C2 = N/A)`.
  - Với trường hợp này, mục 3.2 sẽ cung cấp **danh sách điều kiện con** để bạn thiết kế test sao cho mỗi điều kiện con đều nhận đủ hai kết quả (`Đúng`/`Sai` hoặc `lặp`/`thoát`).

---

# 3. ĐẦU VÀO

## 3.1. Unit cần test
- Mã unit: `U052`
- Tên unit: `process_image`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/image.py`, dòng `124`–`184`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 124 | def process_image(*, image, generate_thumbnail=False):
 125 |     """
 126 |     This function receives an image that has been uploaded, and processes it
 127 |     by reducing its file size and stripping its metadata.
 128 |     All images are converted to WebP.
 129 |     """
 130 |     try:
 131 |         img = load_img(image)
 132 |     except Exception:  # noqa: BLE001 -- worker must not crash
 133 |         # We keep the file rather than deleting user data, but we only ever
 134 |         # serve it as image data type to be safe against e.g. XSS.
 135 |         logger.exception("Failed to process image %s, leaving it in place", image.name)
 136 |         return
 137 |     if not img:
 138 |         if not isinstance(image.field, models.ImageField):
 139 |             return
 140 |         # An image was loaded successfully but is empty / not in an allowed
 141 |         # format, so we delete it.
 142 |         instance = image.instance
 143 |         fields = [image]
 144 |         update_fields = [image.field.name]
 145 |         for size in THUMBNAIL_SIZES:
 146 |             thumbnail_field_name = get_thumbnail_field_name(image, size)
 147 |             try:
 148 |                 instance._meta.get_field(thumbnail_field_name)
 149 |             except FieldDoesNotExist:
 150 |                 continue
 151 |             thumbnail = getattr(instance, thumbnail_field_name)
 152 |             if thumbnail:
 153 |                 fields.append(thumbnail)
 154 |                 update_fields.append(thumbnail_field_name)
 155 |         try:
 156 |             for field in fields:
 157 |                 field.delete(save=False)
 158 |             instance.save(update_fields=update_fields)
 159 |         except Exception:
 160 |             logger.exception("Failed to delete undecodable image %s", image.name)
 161 |         return
 162 |     from PIL import ExifTags, Image, ImageOps  # noqa: PLC0415 -- slow import
 163 | 
 164 |     # We downscale FIRST and then operate on the smaller image to prevent memory issues
 165 |     max_size = (settings.IMAGE_DEFAULT_MAX_WIDTH, settings.IMAGE_DEFAULT_MAX_HEIGHT)
 166 |     if img.getexif().get(ExifTags.Base.Orientation) in (5, 6, 7, 8):
 167 |         max_size = max_size[::-1]
 168 |     img.thumbnail(max_size, resample=Image.Resampling.LANCZOS)
 169 |     ImageOps.exif_transpose(img, in_place=True)
 170 | 
 171 |     # Overwrite the original image with the processed, converted image
 172 |     path = Path(image.path)
 173 |     save_path = path.with_suffix(".webp")
 174 | 
 175 |     image_field = getattr(image.instance, image.field.name)
 176 |     if not _save_image_as_webp(img, image_field, save_path.name, source=image):
 177 |         return
 178 |     if save_path != path:
 179 |         with suppress(Exception):
 180 |             path.unlink()
 181 | 
 182 |     if generate_thumbnail:
 183 |         for size in THUMBNAIL_SIZES:
 184 |             create_thumbnail(image, size, processed_img=img)
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 24, E = 32, V(G) = 10)

START → 1
1   L130–138: try: … if not isinstance(image.field, models.ImageF…   đúng → 2   sai → 3
2   L139: return   → EXIT
3   L142–144: instance = image.instance … update_fields = [image.field.name]   → 4
4   L145: for size in THUMBNAIL_SIZES:   lặp → 5   thoát vòng lặp → 8
5   L146–152: thumbnail_field_name = get_thumbnail_field_n… … if thumbnail:   sai → 4   đúng → 7
6   L149–150: except FieldDoesNotExist: … continue   → 4
7   L153–154: fields.append(thumbnail) … update_fields.append(thumbnail_field_name)   → 4
8   L155: try:   → 9
9   L156: for field in fields:   lặp → 10   thoát vòng lặp → 11
10  L157: field.delete(save=False)   → 9
11  L158: instance.save(update_fields=update_fields)   → 13
12  L159–160: except Exception: … logger.exception("Failed to delete undecodab…   → 13
13  L161: return   → EXIT
14  L165–166: max_size = (settings.IMAGE_DEFAULT_MAX_WIDTH… … if img.getexif().get(ExifTags.Base.Orientati…   đúng → 15   sai → 16
15  L167: max_size = max_size[::-1]   → 16
16  L168–176: img.thumbnail(max_size, resample=Image.Resam… … if not _save_image_as_webp(img, image_field,…   đúng → 17   sai → 18
17  L177: return   → EXIT
18  L178: if save_path != path:   đúng → 19   sai → 20
19  L179–180: with suppress(Exception): … path.unlink()   → 20
20  L182: if generate_thumbnail:   đúng → 21   sai → EXIT
21  L183: for size in THUMBNAIL_SIZES:   lặp → 22   thoát vòng lặp → EXIT
22  L184: create_thumbnail(image, size, processed_img=img)   → 21

Danh sách nhánh C2 cần phủ:
  1. L138→L139 (Đúng)
  2. L138→L142 (Sai)
  3. L145→L146 (lặp)
  4. L145→L155 (thoát vòng lặp)
  5. L152→L145 (Sai)
  6. L152→L153 (Đúng)
  7. L156→L157 (lặp)
  8. L156→L158 (thoát vòng lặp)
  9. L166→L167 (Đúng)
  10. L166→L168 (Sai)
  11. L176→L177 (Đúng)
  12. L176→L178 (Sai)
  13. L178→L179 (Đúng)
  14. L178→L182 (Sai)
  15. L182→L183 (Đúng)
  16. L182→thoát hàm (Sai)
  17. L183→L184 (lặp)
  18. L183→thoát hàm (thoát vòng lặp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U052_process_image.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.image`
- Chữ ký gọi: `def process_image(*, image, generate_thumbnail=False)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST

1. **Phủ 100% nhánh C2**: mọi nhánh (đúng và sai / lặp và thoát) trong CFG ở mục 3.2 đều phải có ít nhất 1 test đi qua (nếu `C2 = N/A`, phủ hết các kết quả của từng điều kiện con).
2. **Dùng ít test nhất có thể**: một test nên đi qua nhiều nhánh chưa được phủ; có thể gom các trường hợp cùng cấu trúc bằng `@pytest.mark.parametrize`.
3. **Mỗi test ứng với một test path**: ghi rõ đường đi qua các node và các nhánh mà test đó phủ.
4. **Dữ liệu đầu vào rõ ràng, đúng định dạng kiểu dữ liệu và tái lập được**:
   - Tuân thủ quy định định dạng ở mục 2 (`int` bước `±1`, `float` 2 chữ số sau dấu phẩy bước `±0.01`, `date` `±1 ngày`, `datetime` `±1 giây`, tập hợp nhỏ gọn).
   - Nếu dùng thời gian hiện tại, cố định bằng `@freeze_time(...)` hoặc dùng độ lệch ngày cố định (`timedelta`).
   - Không phụ thuộc mạng, không đọc file ngoài dự kiến; nếu dùng số ngẫu nhiên phải đặt seed cố định.
5. **Kiểm tra kết quả trả về / ngoại lệ**: mỗi test phải có câu lệnh kiểm tra `assert` hoặc `pytest.raises(...)`.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc mã nguồn (mục 3.1) và CFG / bảng điều kiện (mục 3.2).
2. Liệt kê tất cả các nhánh cần phủ (hoặc các điều kiện con nếu `C2 = N/A`).
3. Chọn các test path từ `START` tới `EXIT` sao cho phủ hết mọi nhánh có thể đi tới.
4. Với mỗi test path: xác định điều kiện đường đi → chọn bộ `Input` cụ thể thỏa điều kiện đó → xác định `Expected Output (EO)`.
5. Viết code `pytest` hoàn chỉnh, kiểm tra lại từng nhánh ở mục 3.2 xem đã có test phủ hết chưa.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

**A. Test paths**

| Path | Đường đi (theo số node) | Các nhánh C2 / điều kiện đi qua |
|---|---|---|
| `P1` | `START → 1 → 2 → ... → EXIT` | `node 1 (L...): Đúng; ...` |

**B. Bộ test case**

| Test Case ID | Path | Input | Expected Output (EO) (`assert`) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| `U052-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U052_process_image.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
