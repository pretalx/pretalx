# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy đọc mã nguồn của **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 và viết **bảng đặc tả hành vi** cho unit đó.

- Dự án: **pretalx** (hệ thống quản lý hội nghị viết bằng Python và Django).
- Dự án không có sẵn tài liệu mô tả chi tiết cho từng hàm. Bạn cần đọc mã nguồn để rút ra **unit làm gì** (với đầu vào nào thì cho ra kết quả nào), **không** kể lại từng câu lệnh bên trong.

---

# 2. KHÁI NIỆM VÀ QUY ƯỚC

- **Unit (đơn vị kiểm thử)**: một hàm riêng lẻ, một phương thức của lớp (`class`), một thuộc tính tự tính (`@property` / `@cached_property`), hoặc hàm khởi tạo đối tượng (`__init__`).
- **Input**: chỉ gồm các dữ liệu **truyền từ bên ngoài vào** unit để quyết định kết quả (tuyệt đối **không** đưa biến cục bộ khai báo hoặc tính toán bên trong thân hàm vào bảng Input). Các nguồn Input hợp lệ gồm:
  - `tham số`: giá trị truyền trực tiếp trong dấu ngoặc của hàm/phương thức.
  - `self`: thuộc tính trạng thái đầu vào đã có sẵn trên đối tượng trước khi gọi.
  - `DB` / `cấu hình` / `request` / `môi trường`: dữ liệu hệ thống gắn trực tiếp với đối tượng/yêu cầu truyền vào (ví dụ sự kiện, thời gian hiện tại, ngôn ngữ).
- **Kiểu dữ liệu & định dạng chuẩn trong bảng Input**: luôn ghi rõ kiểu cụ thể (`int`, `float` / `Decimal` 2 chữ số sau dấu phẩy, `str`, `bool`, `list`/`set`/`dict`, `date` dạng `YYYY-MM-DD`, `datetime` dạng `YYYY-MM-DD HH:MM:SS`, `Enum`, `Model` hoặc `None`).
- **Miền giá trị**: các nhóm giá trị mà unit xử lý khác nhau (ví dụ: không có giá trị `None`, chuỗi rỗng, nhỏ hơn 0, bằng 0, lớn hơn 0; hoặc trước hạn chót, đúng hạn chót, quá hạn chót). Đây là cơ sở để chia nhóm kiểm thử hộp đen ở bước sau.
- **Output**: mọi kết quả có thể xảy ra ứng với từng điều kiện của Input, gồm:
  - Giá trị hàm trả về.
  - Lỗi (ngoại lệ) được ném ra (ghi rõ tên lỗi, ví dụ `ValidationError`, `Http404`, `KeyError`).
  - Thay đổi dữ liệu bên ngoài (ghi vào cơ sở dữ liệu, sửa thuộc tính, gửi email).
- **Precondition**: điều kiện bắt buộc phải thỏa trước khi gọi unit (nếu có).
- **Thứ tự ưu tiên**: các dòng trong bảng Output phải phủ hết mọi trường hợp có thể xảy ra. Nếu nhiều dòng cùng thỏa một lúc, **dòng đứng trước được ưu tiên áp dụng**.
- **Ký hiệu thống nhất**:
  - `"rỗng"`: các giá trị mang nghĩa trống hoặc sai giống nhau khi unit kiểm tra (`None`, `""`, `[]`, `0`).
  - `"—"`: không áp dụng hoặc không cần tách thêm.
  - Rút gọn thông báo dài bằng `"…"` khi phần sau không làm đổi kết quả phân biệt.

---

# 3. ĐẦU VÀO

## 3.1. Thông tin unit
- Mã unit: `U023`
- Tên unit: `XLSXSerializer.render`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/tables/export.py`, dòng `249`–`331` · Độ phức tạp (CC): `19`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 249 |     def render(self, table, file):
 250 |         workbook = xlsxwriter.Workbook(
 251 |             file,
 252 |             {
 253 |                 "constant_memory": True,
 254 |                 "default_format_properties": {
 255 |                     "font_name": "Calibri",  # library default
 256 |                     "font_size": 11,  # library default
 257 |                     "valign": "top",
 258 |                 },
 259 |                 "nan_inf_to_errors": True,
 260 |                 "remove_timezone": True,
 261 |             },
 262 |         )
 263 |         workbook.set_properties(
 264 |             {"title": str(table.export_name or ""), "author": "pretalx"}
 265 |         )
 266 |         worksheet = workbook.add_worksheet(self.sheet_name(table.export_name))
 267 |         worksheet.freeze_panes(1, 0)
 268 |         worksheet.ignore_errors({"number_stored_as_text": "A1:XFD1048576"})
 269 |         worksheet.repeat_rows(0)
 270 |         worksheet.set_landscape()
 271 |         worksheet.fit_to_pages(1, 0)
 272 |         bold = workbook.add_format({"bold": True})
 273 |         wrap = workbook.add_format({"text_wrap": True})
 274 |         checkbox = workbook.add_format(
 275 |             {"checkbox": True}
 276 |         )  # pre-2024 versions show as TRUE / FALSE
 277 |         date_formats = (
 278 |             (
 279 |                 dt.datetime,
 280 |                 workbook.add_format({"num_format": "yyyy-mm-dd hh:mm"}),
 281 |                 "%Y-%m-%d %H:%M",
 282 |             ),
 283 |             (dt.date, workbook.add_format({"num_format": "yyyy-mm-dd"}), "%Y-%m-%d"),
 284 |             (dt.time, workbook.add_format({"num_format": "hh:mm"}), "%H:%M"),
 285 |         )
 286 | 
 287 |         rows = table.as_values()
 288 |         headers = [str(header) for header in next(rows)]
 289 |         # autofit() does not work in constant_memory mode, so we track width while writing.
 290 |         # We add 16 pixels for the filter button, like xlsxwriter does.
 291 |         widths = {
 292 |             col: self.text_width(header) + 16 for col, header in enumerate(headers)
 293 |         }
 294 |         for col, header in enumerate(headers):
 295 |             worksheet.write_string(0, col, header, bold)
 296 |         last_row = 0
 297 |         for last_row, row in enumerate(rows, start=1):
 298 |             for col, raw in enumerate(row):
 299 |                 value = self.format_value(raw)
 300 |                 if value is None:
 301 |                     continue
 302 |                 if isinstance(value, str):
 303 |                     if not re.fullmatch(
 304 |                         r"https?://\S+", value, re.IGNORECASE
 305 |                     ) or worksheet.write_url(last_row, col, value):
 306 |                         # write_url can fail for absurdly long links or too many in one sheet (65530)
 307 |                         worksheet.write_string(
 308 |                             last_row, col, value, wrap if "\n" in value else None
 309 |                         )
 310 |                     text = value
 311 |                 elif isinstance(value, bool):
 312 |                     worksheet.write_boolean(last_row, col, value, checkbox)
 313 |                     text = "TRUE" if value else "FALSE"
 314 |                 elif isinstance(value, (dt.date, dt.time)):
 315 |                     cell_format, pattern = next(
 316 |                         (cell_format, pattern)
 317 |                         for value_type, cell_format, pattern in date_formats
 318 |                         if isinstance(value, value_type)
 319 |                     )
 320 |                     worksheet.write_datetime(last_row, col, value, cell_format)
 321 |                     text = value.strftime(pattern)
 322 |                 else:
 323 |                     worksheet.write_number(last_row, col, value)
 324 |                     text = str(value)
 325 |                 widths[col] = max(widths[col], self.text_width(text))
 326 |         worksheet.autofilter(0, 0, last_row, len(headers) - 1)
 327 |         for col, width in widths.items():
 328 |             # 64 is the default column width. Capping at 500 to keep the table sane.
 329 |             if width > 64:
 330 |                 worksheet.set_column_pixels(col, col, min(width, 500))
 331 |         workbook.close()
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def render(self, table, file)`
- Đường dẫn import: `pretalx.common.tables.export`
- Thuộc lớp: `XLSXSerializer(TableSerializer)`
- Thuộc tính `self` được đọc/gán: `self.format_value`, `self.sheet_name`, `self.text_width`
- Hàm/phương thức được gọi: `enumerate`, `isinstance`, `len`, `max`, `min`, `next`, `re.fullmatch`, `self.format_value`, `self.sheet_name`, `self.text_width`, `str`, `table.as_values`, `value.strftime`, `widths.items`, `workbook.add_format`, `workbook.add_worksheet`, `workbook.close`, `workbook.set_properties`, `worksheet.autofilter`, `worksheet.fit_to_pages`
- Import liên quan trực tiếp trong tệp nguồn:
  - `import datetime as dt`
  - `import re`
  - `import xlsxwriter`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time)

---

# 4. YÊU CẦU ĐỐI VỚI ĐẶC TẢ

1. Mô tả **unit làm gì**, tuyệt đối **không** nhắc tới số dòng lệnh, tên biến tạm bên trong hàm, hay câu lệnh `if`/`else`.
2. Liệt kê **đầy đủ** các biến đầu vào truyền từ bên ngoài vào bảng **Input** (kèm đúng kiểu dữ liệu); **không** đưa biến cục bộ khai báo bên trong thân hàm vào bảng Input.
3. Mỗi dòng ở bảng **Output** phải rõ điều kiện và rõ kết quả; không viết chung chung như *"xử lý bình thường"* hay *"tùy trường hợp"*.
4. Nếu khi đọc mã phát hiện **điểm bất thường nghi ngờ có lỗi** (ví dụ: không kiểm tra giá trị `None`, có thể văng lỗi `KeyError`/`TypeError`, hoặc xử lý trái với thông báo mô tả), ghi rõ vào mục **Ghi chú**.
5. Viết tiếng Việt rõ ràng, mạch lạc; giữ nguyên tên biến/trường/lỗi của Python trong cặp dấu `` `...` ``.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc chữ ký hàm, toàn bộ mã nguồn ở mục 3.2 và ngữ cảnh ở mục 3.3.
2. Ghi lại mọi nguồn dữ liệu unit đọc vào để lập bảng **Input** và chia rõ miền giá trị của từng nguồn.
3. Lần theo logic từ trên xuống dưới để lập bảng **Output** gồm từng điều kiện và kết quả tương ứng theo đúng thứ tự ưu tiên.
4. Kiểm tra lại xem còn tổ hợp đầu vào nào bị sót hoặc trùng lặp không; ghi các lưu ý hoặc lỗi nghi ngờ vào mục **Ghi chú**.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

Trình bày đúng mẫu sau:

### U023 `XLSXSerializer.render`
`common/tables/export.py:249-331` · phương thức · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ... | ... | ... | ... |

**Output**: <kiểu trả về hoặc mô tả ngắn>

| Điều kiện | Kết quả |
|---|---|
| ... | ... |

**Precondition / Ghi chú** (chỉ ghi nếu có Precondition, điểm bất thường, hoặc tác dụng phụ):
- ...

---

# 7. LƯU Ý

- Chỉ suy luận từ mã nguồn và ngữ cảnh được cấp ở mục 3; không tự đoán thêm chức năng không có trong mã.
- Không tham khảo hoặc nhắc tới bộ test có sẵn của dự án (`src/tests/`).
