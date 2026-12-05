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
- Mã unit: `V2-012`
- Tên unit: `talk_card`
- Loại: `hàm`
- Vị trí: `src/pretalx/agenda/views/ascii.py`, dòng `41`–`108` · Độ phức tạp (CC): `10`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  41 | def talk_card(talk, col_width):
  42 |     empty_line = " " * col_width
  43 |     text_width = col_width - 4
  44 |     titlelines = textwrap.wrap(
  45 |         strip_control_characters(
  46 |             talk.submission.title if talk.submission else str(talk.description)
  47 |         ),
  48 |         text_width,
  49 |     )
  50 |     height = talk.duration // 5 - 1
  51 |     yielded_lines = 0
  52 | 
  53 |     max_title_lines = 1 if height <= 5 else height - 4
  54 |     if len(titlelines) > max_title_lines:
  55 |         titlelines, remainder = (
  56 |             titlelines[:max_title_lines],
  57 |             titlelines[max_title_lines:],
  58 |         )
  59 |         last_line = titlelines[-1] + " " + " ".join(remainder)
  60 |         titlelines[-1] = last_line[: text_width - 1] + "…"
  61 | 
  62 |     height_after_title = height - len(titlelines)
  63 |     join_speaker_and_locale = height_after_title <= 3 and talk.submission
  64 |     speaker_str = (
  65 |         strip_control_characters(talk.submission.display_speaker_names)
  66 |         if talk.submission
  67 |         else ""
  68 |     )
  69 |     cutoff = (text_width - 4) if join_speaker_and_locale else text_width
  70 |     speaker_str = (
  71 |         speaker_str[: cutoff - 1] + "…" if len(speaker_str) > cutoff else speaker_str
  72 |     )
  73 | 
  74 |     if height > 4:
  75 |         yield empty_line
  76 |         yielded_lines += 1
  77 |     for line in titlelines:
  78 |         yield f"  \033[1m{line:<{text_width}}\033[0m  "
  79 |         yielded_lines += 1
  80 |     if height_after_title > 2:
  81 |         yield empty_line
  82 |         yielded_lines += 1
  83 |     if speaker_str:
  84 |         if join_speaker_and_locale:
  85 |             yield (
  86 |                 f"  \033[33m{speaker_str:<{text_width - 4}}\033[0m"
  87 |                 f"  \033[38;5;246m{talk.submission.content_locale:<2}\033[0m  "
  88 |             )
  89 |             yielded_lines += 1
  90 |         else:
  91 |             yield f"  \033[33m{speaker_str:<{text_width}}\033[0m  "
  92 |             yielded_lines += 1
  93 |             if height_after_title > 4:
  94 |                 yield empty_line
  95 |                 yielded_lines += 1
  96 |             yield (
  97 |                 " " * (text_width - 2)
  98 |                 + f"  \033[38;5;246m{talk.submission.content_locale}\033[0m  "
  99 |             )
 100 |             yielded_lines += 1
 101 |     elif talk.submission:
 102 |         yield (
 103 |             " " * (text_width - 2)
 104 |             + f"  \033[38;5;246m{talk.submission.content_locale}\033[0m  "
 105 |         )
 106 |         yielded_lines += 1
 107 |     for __ in repeat(None, height - yielded_lines + 1):
 108 |         yield empty_line
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def talk_card(talk, col_width)`
- Đường dẫn import: `pretalx.agenda.views.ascii`
- Hàm/phương thức được gọi: `' '.join`, `len`, `repeat`, `str`, `strip_control_characters`, `textwrap.wrap`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from itertools import repeat`
  - `from pretalx.common.text.xml import strip_control_characters`
  - `import textwrap`
- Driver gọi trực tiếp: `from pretalx.agenda.views.ascii import talk_card; talk_card(...)`
- Số lời gọi cần thay bằng stub: `1` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): strip_control_characters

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

### V2-012 `talk_card`
`agenda/views/ascii.py:41-108` · hàm · CC 10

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
