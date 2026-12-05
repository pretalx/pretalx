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
- Mã unit: `V2-007`
- Tên unit: `ProfilePictureField.clean`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/forms/fields.py`, dòng `291`–`350`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 291 |     def clean(self, value, initial=None):
 292 |         if not isinstance(value, dict):
 293 |             return None
 294 | 
 295 |         action = value.get("action", "keep")
 296 |         file = value.get("file")
 297 | 
 298 |         if action == "keep":
 299 |             if self.required and not self.current_picture:
 300 |                 raise ValidationError(
 301 |                     _("Please provide a profile picture!"), code="required"
 302 |                 )
 303 |             return None
 304 | 
 305 |         if action == "remove":
 306 |             if self.required:
 307 |                 raise ValidationError(
 308 |                     _("Please provide a profile picture!"), code="required"
 309 |                 )
 310 |             return False
 311 | 
 312 |         if action.startswith("select_"):
 313 |             if self.upload_only:
 314 |                 raise ValidationError(_("Invalid picture selection."), code="invalid")
 315 |             pk_str = action[len("select_") :]
 316 |             try:
 317 |                 pk = int(pk_str)
 318 |             except (ValueError, TypeError):
 319 |                 raise ValidationError(
 320 |                     _("Invalid picture selection."), code="invalid"
 321 |                 ) from None
 322 |             try:
 323 |                 return ProfilePicture.objects.get(pk=pk, user=self.user)
 324 |             except ProfilePicture.DoesNotExist:
 325 |                 raise ValidationError(
 326 |                     _("Invalid picture selection."), code="invalid"
 327 |                 ) from None
 328 | 
 329 |         if action == "upload":
 330 |             if not file:
 331 |                 raise ValidationError(_("No file was uploaded."), code="required")
 332 |             extension = Path(file.name).suffix.lower()
 333 |             valid_type = (
 334 |                 extension in IMAGE_EXTENSIONS
 335 |                 and file.content_type in self.ALLOWED_TYPES
 336 |             )
 337 |             if not valid_type:
 338 |                 raise ValidationError(
 339 |                     _("Please upload an image file (JPG, PNG, GIF, or WebP)."),
 340 |                     code="invalid",
 341 |                 )
 342 |             if file.size > self.MAX_SIZE:
 343 |                 raise ValidationError(
 344 |                     _("Please do not upload files larger than {size}!").format(
 345 |                         size="10 MB"
 346 |                     ),
 347 |                     code="invalid",
 348 |                 )
 349 |             validate_image(file)
 350 |             return file
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 11 (Tổng nhánh C2: 22; N = 26, E = 36, V(G) = 12)

START → 1
1   L292: if not isinstance(value, dict):   đúng → 2   sai → 3
2   L293: return None   → EXIT
3   L295–298: action = value.get("action", "keep") … if action == "keep":   đúng → 4   sai → 7
4   L299: if self.required and not self.current_picture:   đúng → 5   sai → 6
5   L300: raise ValidationError(   → EXIT
6   L303: return None   → EXIT
7   L305: if action == "remove":   sai → 11   đúng → 8
8   L306: if self.required:   sai → 10   đúng → 9
9   L307: raise ValidationError(   → EXIT
10  L310: return False   → EXIT
11  L312: if action.startswith("select_"):   đúng → 12   sai → 17
12  L313: if self.upload_only:   đúng → 13   sai → 14
13  L314: raise ValidationError(_("Invalid picture selection."), code="invalid")   → EXIT
14  L315–323: pk_str = action[len("select_") :] … return ProfilePicture.objects.get(pk=pk, use…   → EXIT
15  L318–319: except (ValueError, TypeError): … raise ValidationError(   → EXIT
16  L324–325: except ProfilePicture.DoesNotExist: … raise ValidationError(   → EXIT
17  L329: if action == "upload":   đúng → 18   sai → EXIT
18  L330: if not file:   đúng → 19   sai → 20
19  L331: raise ValidationError(_("No file was uploaded."), code="required")   → EXIT
20  L332–337: extension = Path(file.name).suffix.lower() … if not valid_type:   đúng → 21   sai → 22
21  L338: raise ValidationError(   → EXIT
22  L342: if file.size > self.MAX_SIZE:   đúng → 23   sai → 24
23  L343: raise ValidationError(   → EXIT
24  L349–350: validate_image(file) … return file   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L292→L293 (Đúng)
  2. L292→L295 (Sai)
  3. L298→L299 (Đúng)
  4. L298→L305 (Sai)
  5. L299→L300 (Đúng)
  6. L299→L303 (Sai)
  7. L305→L306 (Đúng)
  8. L305→L312 (Sai)
  9. L306→L307 (Đúng)
  10. L306→L310 (Sai)
  11. L312→L313 (Đúng)
  12. L312→L329 (Sai)
  13. L313→L314 (Đúng)
  14. L313→L315 (Sai)
  15. L329→L330 (Đúng)
  16. L329→thoát hàm (Sai)
  17. L330→L331 (Đúng)
  18. L330→L332 (Sai)
  19. L337→L338 (Đúng)
  20. L337→L342 (Sai)
  21. L342→L343 (Đúng)
  22. L342→L349 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_007_ProfilePictureField_clean.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.forms.fields`
- Chữ ký gọi: `def clean(self, value, initial=None)`
- Phương thức của lớp `ProfilePictureField`
  - Hàm khởi tạo gốc: `def __init__(self, *args, user=None, current_picture=None, upload_only=False, **kwargs)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.forms.fields import ProfilePictureField; ProfilePictureField.clean(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): validate_image | truy cập CSDL qua ORM/transaction (thay bằng stub): ProfilePicture.objects.get | gọi trên tham số đầu vào (driver truyền đối tượng giả): value.get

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
| `V2-007-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_007_ProfilePictureField_clean.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
