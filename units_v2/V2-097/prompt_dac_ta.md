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
- Mã unit: `V2-097`
- Tên unit: `AccessCodeSendForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/submission/interfaces/forms/access_code.py`, dòng `58`–`116` · Độ phức tạp (CC): `5`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  58 |     def __init__(self, *args, instance, user, **kwargs):
  59 |         event_name = str(instance.event.name)
  60 |         subject = _("Access code for the {event_name} CfP").format(
  61 |             event_name=event_name
  62 |         )
  63 |         text_template = (
  64 |             _("""Hi!
  65 | 
  66 | This is an access code for the {event_name} CfP.""").format(event_name=event_name)
  67 |             + " "
  68 |         )
  69 |         tracks = list(instance.tracks.all())
  70 |         if tracks:
  71 |             track_names = ", ".join(str(t.name) for t in tracks)
  72 |             text_template += (
  73 |                 _(
  74 |                     "It will allow you to submit a proposal to the following track(s): {tracks}."
  75 |                 ).format(tracks=track_names)
  76 |                 + " "
  77 |             )
  78 |         submission_types = list(instance.submission_types.all())
  79 |         if submission_types:
  80 |             type_names = ", ".join(str(t.name) for t in submission_types)
  81 |             text_template += (
  82 |                 _("It is valid for the following session type(s): {types}.").format(
  83 |                     types=type_names
  84 |                 )
  85 |                 + " "
  86 |             )
  87 |         if not tracks and not submission_types:
  88 |             text_template += (
  89 |                 str(_("It will allow you to submit a proposal to our CfP.")) + " "
  90 |             )
  91 |         if instance.valid_until:
  92 |             text_template += (
  93 |                 str(
  94 |                     _("This access code is valid until {date}.").format(
  95 |                         date=instance.valid_until.strftime("%Y-%m-%d %H:%M")
  96 |                     )
  97 |                 )
  98 |                 + " "
  99 |             )
 100 |         text_template += _("""
 101 | Please follow this URL to use the code:
 102 | 
 103 |   {url}
 104 | 
 105 | I’m looking forward to your proposal!
 106 | {inviting_speaker}""")
 107 |         context = get_mail_context(
 108 |             event=instance.event,
 109 |             inviting_user=user,
 110 |             safe_extra_context={"url": instance.urls.cfp_url},
 111 |         )
 112 |         initial = kwargs.get("initial", {})
 113 |         initial["subject"] = truncate_subject(subject)
 114 |         initial["text"] = format_map(text_template, context)
 115 |         kwargs["initial"] = initial
 116 |         super().__init__(*args, **kwargs)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def __init__(self, *args, instance, user, **kwargs)`
- Đường dẫn import: `pretalx.submission.interfaces.forms.access_code`
- Thuộc lớp: `AccessCodeSendForm(forms.Form)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, instance, user, **kwargs)`
- Hàm/phương thức được gọi: `', '.join`, `_`, `_('Access code for the {event_name} CfP').format`, `_('Hi!\n\nThis is an access code for the {event_name} CfP.'…`, `_('It is valid for the following session type(s): {types}.'…`, `_('It will allow you to submit a proposal to the following …`, `_('This access code is valid until {date}.').format`, `format_map`, `get_mail_context`, `instance.submission_types.all`, `instance.tracks.all`, `instance.valid_until.strftime`, `kwargs.get`, `list`, `str`, `super`, `super().__init__`, `truncate_subject`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.common.text.formatting import format_map`
  - `from pretalx.mail.domain.context import get_mail_context`
  - `from pretalx.mail.domain.render import truncate_subject`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation)
- Driver gọi trực tiếp: `from pretalx.submission.interfaces.forms.access_code import AccessCodeSendForm; AccessCodeSendForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): get_mail_context, truncate_subject, format_map | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | gọi trên tham số đầu vào (driver truyền đối tượng giả): kwargs.get, instance.tracks.all, instance.submission_types.all, instance.valid_until.strftime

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

### V2-097 `AccessCodeSendForm.__init__`
`submission/interfaces/forms/access_code.py:58-116` · hàm khởi tạo (__init__) · CC 5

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
