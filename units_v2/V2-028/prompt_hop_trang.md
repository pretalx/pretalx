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
- Mã unit: `V2-028`
- Tên unit: `UploadView.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/api/views/upload.py`, dòng `56`–`88`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  38 |     @extend_schema(
  39 |         operation_id="File upload",
  40 |         description="Upload a file (image, PDF or office document) for temporary "
  41 |         "storage. Allowed file types match the web interface: images (PNG, JPEG, "
  42 |         "GIF, WebP), PDF, office documents (DOC, DOCX, XLS, XLSX, PPT, PPTX, ODT, "
  43 |         "ODS, ODP, RTF, TXT, CSV), and ZIP archives.",
  44 |         request={
  45 |             "multipart/form-data": {
  46 |                 "type": "object",
  47 |                 "properties": {"file": {"type": "string", "format": "binary"}},
  48 |             }
  49 |         },
  50 |         responses={
  51 |             201: FileResponseSerializer,
  52 |             400: {"type": "object", "description": "Validation error"},
  53 |         },
  54 |         tags=["file-uploads"],
  55 |     )
  56 |     def post(self, request):
  57 |         if not request.auth.has_any_write_permission():
  58 |             raise PermissionDenied
  59 |         file_obj = request.data.get("file")
  60 |         if not file_obj:
  61 |             raise ValidationError("No file has been submitted.")
  62 |         if file_obj.size > settings.FILE_UPLOAD_DEFAULT_LIMIT:
  63 |             raise ValidationError(str(SizeFileInput.get_size_warning()))
  64 |         # ignore e.g. "; charset=…"
  65 |         content_type = file_obj.content_type.split(";")[0].strip().lower()
  66 |         if not (allowed_extensions := self.allowed_types.get(content_type)):
  67 |             raise ValidationError("Content type is not allowed.")
  68 |         if not any(file_obj.name.lower().endswith(ext) for ext in allowed_extensions):
  69 |             raise ValidationError(
  70 |                 f'File name "{file_obj.name}" has an invalid extension for type "{content_type}"'
  71 |             )
  72 | 
  73 |         if content_type in IMAGE_UPLOAD_TYPES:
  74 |             try:
  75 |                 validate_image(file_obj)
  76 |             except DjangoValidationError as e:
  77 |                 raise ValidationError(e.message) from None
  78 | 
  79 |         cf = CachedFile.objects.create(
  80 |             expires=now() + dt.timedelta(days=1),
  81 |             timestamp=now(),
  82 |             filename=file_obj.name,
  83 |             content_type=content_type,
  84 |             session_key=f"api-upload-{request.auth.token}",
  85 |         )
  86 |         cf.file.save(file_obj.name, file_obj, save=False)
  87 |         cf.save(update_fields=("file",))
  88 |         return Response({"id": f"file:{cf.pk}"}, status=201)
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 6 (Tổng nhánh C2: 12; N = 16, E = 21, V(G) = 7)

START → 1
1   L57: if not request.auth.has_any_write_permission():   đúng → 2   sai → 3
2   L58: raise PermissionDenied   → EXIT
3   L59–60: file_obj = request.data.get("file") … if not file_obj:   đúng → 4   sai → 5
4   L61: raise ValidationError("No file has been submitted.")   → EXIT
5   L62: if file_obj.size > settings.FILE_UPLOAD_DEFAULT_LIMIT:   đúng → 6   sai → 7
6   L63: raise ValidationError(str(SizeFileInput.get_size_warning()))   → EXIT
7   L65–66: content_type = file_obj.content_type.split("… … if not (allowed_extensions := self.allowed_t…   đúng → 8   sai → 9
8   L67: raise ValidationError("Content type is not allowed.")   → EXIT
9   L68: if not any(file_obj.name.lower().endswith(ext) for ext in allowed_extensions):   đúng → 10   sai → 11
10  L69: raise ValidationError(   → EXIT
11  L73: if content_type in IMAGE_UPLOAD_TYPES:   đúng → 12   sai → 14
12  L74–75: try: … validate_image(file_obj)   → 14
13  L76–77: except DjangoValidationError as e: … raise ValidationError(e.message) from None   → EXIT
14  L79–88: cf = CachedFile.objects.create( … return Response({"id": f"file:{cf.pk}"}, sta…   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L57→L58 (Đúng)
  2. L57→L59 (Sai)
  3. L60→L61 (Đúng)
  4. L60→L62 (Sai)
  5. L62→L63 (Đúng)
  6. L62→L65 (Sai)
  7. L66→L67 (Đúng)
  8. L66→L68 (Sai)
  9. L68→L69 (Đúng)
  10. L68→L73 (Sai)
  11. L73→L74 (Đúng)
  12. L73→L79 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_028_UploadView_post.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.api.views.upload`
- Chữ ký gọi: `def post(self, request)`
- Phương thức của lớp `UploadView`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Thời gian hiện tại (cố định bằng @freeze_time); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.api.views.upload import UploadView; UploadView.post(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): extend_schema, validate_image, SizeFileInput.get_size_warning | truy cập CSDL qua ORM/transaction (thay bằng stub): CachedFile.objects.create | phương thức/thuộc tính của self/cls (đối tượng giả): self.allowed_types.get | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.data.get, request.auth.has_any_write_permission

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
| `V2-028-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_028_UploadView_post.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
