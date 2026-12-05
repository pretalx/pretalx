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
- Mã unit: `V2-194`
- Tên unit: `SubmissionCard.draw`
- Loại: `phương thức`
- Vị trí: `src/pretalx/submission/interfaces/cards.py`, dòng `107`–`162` · Độ phức tạp (CC): `3`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 107 |     def draw(self):
 108 |         self.text_location = 0
 109 |         self.canv.rect(0, 0, self.width, self.height)
 110 | 
 111 |         self.canv.rotate(90)
 112 |         self.canv.setFont(self.heading_font_name, 16)
 113 |         self.canv.drawString(
 114 |             25 * mm, -12 * mm, _text(self.submission.submission_type.name)
 115 |         )
 116 |         self.canv.rotate(-90)
 117 | 
 118 |         qr_code = qr.QrCodeWidget(self.submission.orga_urls.quick_schedule.full())
 119 |         bounds = qr_code.getBounds()
 120 |         width = bounds[2] - bounds[0]
 121 |         height = bounds[3] - bounds[1]
 122 |         drawing = Drawing(45, 45, transform=[45 / width, 0, 0, 45 / height, 0, 0])
 123 |         drawing.add(qr_code)
 124 |         renderPDF.draw(drawing, self.canv, 15, 10)
 125 | 
 126 |         self.render_paragraph(
 127 |             Paragraph(_text(self.submission.title, 200), style=self.styles["Title"]),
 128 |             gap=10,
 129 |         )
 130 |         self.render_paragraph(
 131 |             Paragraph(
 132 |                 _text(
 133 |                     ", ".join(
 134 |                         s.get_display_name() for s in self.submission.sorted_speakers
 135 |                     )
 136 |                 ),
 137 |                 style=self.styles["Speaker"],
 138 |             )
 139 |         )
 140 |         self.render_paragraph(
 141 |             Paragraph(
 142 |                 _("{} minutes, #{}, {}, {}").format(
 143 |                     self.submission.get_duration(),
 144 |                     self.submission.code,
 145 |                     self.submission.content_locale,
 146 |                     self.submission.state,
 147 |                 ),
 148 |                 style=self.styles["Meta"],
 149 |             )
 150 |         )
 151 | 
 152 |         if self.submission.abstract:
 153 |             self.render_paragraph(
 154 |                 Paragraph(
 155 |                     _text(self.submission.abstract, 140), style=self.styles["Meta"]
 156 |                 )
 157 |             )
 158 | 
 159 |         if self.submission.notes:
 160 |             self.render_paragraph(
 161 |                 Paragraph(_text(self.submission.notes, 140), style=self.styles["Meta"])
 162 |             )
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def draw(self)`
- Đường dẫn import: `pretalx.submission.interfaces.cards`
- Thuộc lớp: `SubmissionCard(Flowable)`
- Hàm khởi tạo của lớp: `def __init__(self, submission, styles, width, heading_font_name)`
- Thuộc tính `self` được đọc/gán: `self.canv`, `self.heading_font_name`, `self.height`, `self.render_paragraph`, `self.styles`, `self.submission`, `self.text_location`, `self.width`
- Hàm/phương thức được gọi: `', '.join`, `Drawing`, `Paragraph`, `_`, `_('{} minutes, #{}, {}, {}').format`, `_text`, `drawing.add`, `qr.QrCodeWidget`, `qr_code.getBounds`, `renderPDF.draw`, `s.get_display_name`, `self.canv.drawString`, `self.canv.rect`, `self.canv.rotate`, `self.canv.setFont`, `self.render_paragraph`, `self.submission.get_duration`, `self.submission.orga_urls.quick_schedule.full`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.translation import gettext_lazy as _`
  - `from reportlab.graphics import renderPDF`
  - `from reportlab.graphics.barcode import qr`
  - `from reportlab.graphics.shapes import Drawing`
  - `from reportlab.lib.units import mm`
  - `from reportlab.platypus import Paragraph`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation)
- Driver gọi trực tiếp: `from pretalx.submission.interfaces.cards import SubmissionCard; SubmissionCard.draw(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `1` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp/biến cùng module (thay bằng stub): _text | phương thức/thuộc tính của self/cls (đối tượng giả): self.canv.rect, self.canv.rotate, self.canv.setFont, self.canv.drawString, self.render_paragraph, self.submission.orga_urls.quick_schedule.full, … (+1)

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

### V2-194 `SubmissionCard.draw`
`submission/interfaces/cards.py:107-162` · phương thức · CC 3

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
