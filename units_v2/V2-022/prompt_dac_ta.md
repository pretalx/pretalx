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
- Mã unit: `V2-022`
- Tên unit: `check_access_permissions`
- Loại: `hàm`
- Vị trí: `src/pretalx/event/validators/organiser.py`, dòng `9`–`74` · Độ phức tạp (CC): `8`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
   9 | def check_access_permissions(organiser, exclude_team=None):
  10 |     """Validate that an organiser still has the required team coverage.
  11 | 
  12 |     Run inside a transaction after any team or permission change. Raises if
  13 |     coverage is broken, returns a list of ``(code, message)`` warnings for
  14 |     softer issues that should be surfaced but not block the change.
  15 | 
  16 |     Pass ``exclude_team`` to dry-run the deletion of that team.
  17 |     """
  18 |     warnings = []
  19 |     qs = (
  20 |         organiser.teams.all()
  21 |         .annotate(member_count=Count("members"))
  22 |         .filter(member_count__gt=0)
  23 |         .prefetch_related("limit_events")
  24 |     )
  25 |     if exclude_team is not None:
  26 |         qs = qs.exclude(pk=exclude_team.pk)
  27 |     teams = list(qs)  # Prevent knock-on queries
  28 |     if not [t for t in teams if t.can_change_teams]:
  29 |         raise ValidationError(
  30 |             _(
  31 |                 "There must be at least one team with the permission to change teams, as otherwise nobody can create new teams or grant permissions to existing teams."
  32 |             )
  33 |         )
  34 |     if not [t for t in teams if t.can_create_events]:
  35 |         warnings.append(
  36 |             (
  37 |                 "no_can_create_events",
  38 |                 _("Nobody on your teams has the permission to create new events."),
  39 |             )
  40 |         )
  41 |     if not [t for t in teams if t.can_change_organiser_settings]:
  42 |         warnings.append(
  43 |             (
  44 |                 "no_can_change_organiser_settings",
  45 |                 _(
  46 |                     "Nobody on your teams has the permission to change organiser-level settings."
  47 |                 ),
  48 |             )
  49 |         )
  50 | 
  51 |     for event in organiser.events.all():
  52 |         event_teams = [
  53 |             t for t in teams if t.all_events or event in t.limit_events.all()
  54 |         ]
  55 |         if not event_teams:
  56 |             raise ValidationError(
  57 |                 str(
  58 |                     _(
  59 |                         "There must be at least one team with access to every event. Currently, nobody has access to {event_name}."
  60 |                     )
  61 |                 ).format(event_name=event.name)
  62 |             )
  63 |         if not [t for t in event_teams if t.can_change_event_settings]:
  64 |             warnings.append(
  65 |                 (
  66 |                     "no_can_change_event_settings",
  67 |                     str(
  68 |                         _(
  69 |                             "Nobody on your teams has the permissions to change settings for the event {event_name}"
  70 |                         )
  71 |                     ).format(event_name=event.name),
  72 |                 )
  73 |             )
  74 |     return warnings
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def check_access_permissions(organiser, exclude_team=None)`
- Đường dẫn import: `pretalx.event.validators.organiser`
- Hàm/phương thức được gọi: `Count`, `ValidationError`, `_`, `list`, `organiser.events.all`, `organiser.teams.all`, `organiser.teams.all().annotate`, `organiser.teams.all().annotate(member_count=Count('members'…`, `qs.exclude`, `str`, `str(_('Nobody on your teams has the permissions to change s…`, `str(_('There must be at least one team with access to every…`, `t.limit_events.all`, `warnings.append`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.core.exceptions import ValidationError`
  - `from django.db.models import Count`
  - `from django.utils.translation import gettext_lazy as _`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.event.validators.organiser import check_access_permissions; check_access_permissions(...)`
- Số lời gọi cần thay bằng stub: `1` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: truy cập CSDL qua ORM/transaction (thay bằng stub): Count | gọi trên tham số đầu vào (driver truyền đối tượng giả): organiser.teams.all().annotate(member_count=Count('members'…, organiser.events.all, organiser.teams.all().annotate, organiser.teams.all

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

### V2-022 `check_access_permissions`
`event/validators/organiser.py:9-74` · hàm · CC 8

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
