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
- Mã unit: `V2-078`
- Tên unit: `markdown_engine`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/templatetags/rich_text.py`, dòng `278`–`339` · Độ phức tạp (CC): `5`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 277 | @cache
 278 | def markdown_engine():
 279 |     """Return the shared ``markdown.Markdown`` instance. Inline because
 280 |     importing Markdown is slow.
 281 | 
 282 |     The Markdown instance is stateful, you must call .reset() before
 283 |     calling .convert()."""
 284 |     import markdown  # noqa: PLC0415 -- slow import
 285 | 
 286 |     class StrikeThroughExtension(markdown.Extension):
 287 |         def extendMarkdown(self, md):
 288 |             md.inlinePatterns.register(
 289 |                 markdown.inlinepatterns.SimpleTagPattern(STRIKETHROUGH_RE, "del"),
 290 |                 "strikethrough",
 291 |                 200,
 292 |             )
 293 | 
 294 |     class BreaklessListPreprocessor(markdown.preprocessors.Preprocessor):
 295 |         """Insert a blank line before a list.
 296 | 
 297 |         Python-Markdown is committed to matching Markdown.pl rather
 298 |         de-facto standards like CommonMark, GHFM etc. Requiring an
 299 |         empty line before lists is a super common footgun, so we insert
 300 |         an empty line when we infer (see regex comment) that the user
 301 |         intended to start a list."""
 302 | 
 303 |         def run(self, lines):
 304 |             new_lines = []
 305 |             previous_was_list_item = False
 306 |             for line in lines:
 307 |                 if LIST_INTERRUPT_RE.match(line):
 308 |                     # Only inserting before the first list item so that
 309 |                     # a tight list remains tight.
 310 |                     if not previous_was_list_item:
 311 |                         new_lines.append("")
 312 |                     previous_was_list_item = True
 313 |                 elif not line.strip():
 314 |                     previous_was_list_item = False
 315 |                 new_lines.append(line)
 316 |             return new_lines
 317 | 
 318 |     class BreaklessListExtension(markdown.Extension):
 319 |         def extendMarkdown(self, md):
 320 |             md.preprocessors.register(
 321 |                 # Low priority chosen to not accidentally put lists in
 322 |                 # fenced code blocks.
 323 |                 BreaklessListPreprocessor(md),
 324 |                 "breakless_lists",
 325 |                 6,
 326 |             )
 327 | 
 328 |     return markdown.Markdown(
 329 |         extensions=[
 330 |             "markdown.extensions.nl2br",
 331 |             "markdown.extensions.sane_lists",
 332 |             "markdown.extensions.tables",
 333 |             "markdown.extensions.fenced_code",
 334 |             "markdown.extensions.codehilite",
 335 |             "markdown.extensions.md_in_html",
 336 |             StrikeThroughExtension(),
 337 |             BreaklessListExtension(),
 338 |         ]
 339 |     )
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def markdown_engine()`
- Đường dẫn import: `pretalx.common.templatetags.rich_text`
- Decorator: `cache`
- Hàm/phương thức được gọi: `BreaklessListExtension`, `BreaklessListPreprocessor`, `LIST_INTERRUPT_RE.match`, `StrikeThroughExtension`, `line.strip`, `markdown.Markdown`, `markdown.inlinepatterns.SimpleTagPattern`, `md.inlinePatterns.register`, `md.preprocessors.register`, `new_lines.append`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from functools import cache`
- Driver gọi trực tiếp: `from pretalx.common.templatetags.rich_text import markdown_engine; markdown_engine(...)`
- Số lời gọi cần thay bằng stub: `1` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp/biến cùng module (thay bằng stub): LIST_INTERRUPT_RE.match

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

### V2-078 `markdown_engine`
`common/templatetags/rich_text.py:278-339` · hàm · CC 5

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
