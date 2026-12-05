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
- Mã unit: `V2-059`
- Tên unit: `render_diff`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/text/diff.py`, dòng `88`–`155` · Độ phức tạp (CC): `6`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  88 | def render_diff(old_value, new_value, threshold=None, markdown=True):
  89 |     """
  90 |     Render a diff between old and new values.
  91 | 
  92 |     Returns:
  93 |         dict with:
  94 |         - is_diff: bool indicating if diff was applied
  95 |         - old: original old value (if not diff)
  96 |         - new: original new value (if not diff)
  97 |         - old_html: rendered HTML for old value (if diff)
  98 |         - new_html: rendered HTML for new value (if diff)
  99 |     """
 100 |     old_str = str(old_value) if old_value is not None else ""
 101 |     new_str = str(new_value) if new_value is not None else ""
 102 | 
 103 |     should_diff = (
 104 |         isinstance(old_value, (str, type(None)))
 105 |         and isinstance(new_value, (str, type(None)))
 106 |         and old_value
 107 |         and new_value
 108 |         and (not threshold or (len(old_str) >= threshold or len(new_str) >= threshold))
 109 |     )
 110 | 
 111 |     if not should_diff:
 112 |         result = {"is_diff": False}
 113 |         if not markdown:
 114 |             return result
 115 |         if detect_markdown(old_value):
 116 |             result["old_html"] = mark_safe(render_markdown(old_value))  # noqa: S308  -- render_markdown sanitises
 117 |         if detect_markdown(new_value):
 118 |             result["new_html"] = mark_safe(render_markdown(new_value))  # noqa: S308  -- render_markdown sanitises
 119 |         return result
 120 | 
 121 |     # Calculate word-level diff
 122 |     dmp = diff_match_patch()
 123 |     (old_chars, new_chars), token_array = _tokens_to_chars(old_str, new_str)
 124 |     diffs = dmp.diff_main(old_chars, new_chars, False)
 125 |     dmp.diff_cleanupSemantic(diffs)
 126 | 
 127 |     # Generate HTML for old and new versions
 128 |     old_html_parts = []
 129 |     new_html_parts = []
 130 |     old_line_start = new_line_start = True
 131 |     for op, chars in diffs:
 132 |         text = "".join(token_array[ord(char)] for char in chars)
 133 |         match op:
 134 |             case diff_match_patch.DIFF_DELETE:
 135 |                 old_html_parts.append(_render_change("del", text, old_line_start))
 136 |                 old_line_start = text.endswith("\n")
 137 |             case diff_match_patch.DIFF_INSERT:
 138 |                 new_html_parts.append(_render_change("ins", text, new_line_start))
 139 |                 new_line_start = text.endswith("\n")
 140 |             case _:
 141 |                 old_html_parts.append(escape(text))
 142 |                 new_html_parts.append(escape(text))
 143 |                 old_line_start = new_line_start = text.endswith("\n")
 144 | 
 145 |     old_html = "".join(old_html_parts)
 146 |     new_html = "".join(new_html_parts)
 147 |     if markdown and (detect_markdown(old_str) or detect_markdown(new_str)):
 148 |         old_html = render_markdown(old_html)
 149 |         new_html = render_markdown(new_html)
 150 | 
 151 |     return {
 152 |         "is_diff": True,
 153 |         "old_html": mark_safe(old_html),  # noqa: S308  -- built from escape() and render_markdown
 154 |         "new_html": mark_safe(new_html),  # noqa: S308  -- built from escape() and render_markdown
 155 |     }
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def render_diff(old_value, new_value, threshold=None, markdown=True)`
- Đường dẫn import: `pretalx.common.text.diff`
- Hàm/phương thức được gọi: `''.join`, `_render_change`, `_tokens_to_chars`, `detect_markdown`, `diff_match_patch`, `dmp.diff_cleanupSemantic`, `dmp.diff_main`, `escape`, `isinstance`, `len`, `mark_safe`, `new_html_parts.append`, `old_html_parts.append`, `ord`, `render_markdown`, `str`, `text.endswith`, `type`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from diff_match_patch import diff_match_patch`
  - `from django.utils.html import escape`
  - `from django.utils.safestring import mark_safe`
  - `from pretalx.common.templatetags.rich_text import render_markdown`
- Driver gọi trực tiếp: `from pretalx.common.text.diff import render_diff; render_diff(...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): render_markdown | hàm/lớp/biến cùng module (thay bằng stub): _tokens_to_chars, detect_markdown, _render_change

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

### V2-059 `render_diff`
`common/text/diff.py:88-155` · hàm · CC 6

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
