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
- Mã unit: `V2-050`
- Tên unit: `ProfilePictureWidget.picture_options`
- Loại: `thuộc tính (@property / @cached_property)`
- Vị trí: `src/pretalx/common/forms/widgets.py`, dòng `700`–`745` · Độ phức tạp (CC): `6`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 699 |     @cached_property
 700 |     def picture_options(self):
 701 |         current = None
 702 |         if self.current_picture and self.current_picture.has_avatar:
 703 |             current = {
 704 |                 "pk": self.current_picture.pk,
 705 |                 "url": self.current_picture.avatar.url,
 706 |                 "thumbnail_url": self.current_picture.get_avatar_url(
 707 |                     thumbnail="default"
 708 |                 )
 709 |                 or self.current_picture.avatar.url,
 710 |             }
 711 | 
 712 |         other_pictures = []
 713 |         if self.user and not self.upload_only:
 714 |             with scopes_disabled():
 715 |                 pictures = (
 716 |                     ProfilePicture.objects.filter(user=self.user)
 717 |                     .filter(avatar__gt="")
 718 |                     .annotate(event_count=Count("speakers__event", distinct=True))
 719 |                     .select_related("user")
 720 |                     .prefetch_related("speakers__event")
 721 |                     .order_by("-updated")
 722 |                 )
 723 |                 for pic in pictures:
 724 |                     is_current = (
 725 |                         self.current_picture and pic.pk == self.current_picture.pk
 726 |                     )
 727 |                     event_count = pic.event_count
 728 |                     if event_count == 1:
 729 |                         first_speaker = next(iter(pic.speakers.all()), None)
 730 |                         label = str(first_speaker.event.name) if first_speaker else ""
 731 |                     elif event_count > 1:
 732 |                         label = _("{count} events").format(count=event_count)
 733 |                     else:
 734 |                         label = ""
 735 |                     other_pictures.append(
 736 |                         {
 737 |                             "pk": pic.pk,
 738 |                             "url": pic.avatar.url,
 739 |                             "thumbnail_url": pic.get_avatar_url(thumbnail="default")
 740 |                             or pic.avatar.url,
 741 |                             "label": label,
 742 |                             "is_current": is_current,
 743 |                         }
 744 |                     )
 745 |         return {"current_picture": current, "other_pictures": other_pictures}
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def picture_options(self)`
- Đường dẫn import: `pretalx.common.forms.widgets`
- Decorator: `cached_property`
- Thuộc lớp: `ProfilePictureWidget(forms.Widget)`
- Hàm khởi tạo của lớp: `def __init__(self, user=None, current_picture=None, upload_only=False, attrs=None)`
- Thuộc tính `self` được đọc/gán: `self.current_picture`, `self.upload_only`, `self.user`
- Hàm/phương thức được gọi: `Count`, `ProfilePicture.objects.filter`, `ProfilePicture.objects.filter(user=self.user).filter`, `ProfilePicture.objects.filter(user=self.user).filter(avatar…`, `_`, `_('{count} events').format`, `iter`, `next`, `other_pictures.append`, `pic.get_avatar_url`, `pic.speakers.all`, `scopes_disabled`, `self.current_picture.get_avatar_url`, `str`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db.models import Count`
  - `from django.utils.functional import cached_property`
  - `from django.utils.translation import gettext_lazy as _`
  - `from django_scopes import scopes_disabled`
  - `from pretalx.person.models import ProfilePicture`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.forms.widgets import ProfilePictureWidget; ProfilePictureWidget.picture_options(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: truy cập CSDL qua ORM/transaction (thay bằng stub): ProfilePicture.objects.filter(user=self.user).filter(avatar…, ProfilePicture.objects.filter(user=self.user).filter, Count, ProfilePicture.objects.filter | phương thức/thuộc tính của self/cls (đối tượng giả): self.current_picture.get_avatar_url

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

### V2-050 `ProfilePictureWidget.picture_options`
`common/forms/widgets.py:700-745` · thuộc tính (@property / @cached_property) · CC 6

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
