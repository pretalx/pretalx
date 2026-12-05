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
- Mã unit: `V2-288`
- Tên unit: `speaker_access_events_for_user`
- Loại: `hàm`
- Vị trí: `src/pretalx/event/domain/queries/team.py`, dòng `9`–`51` · Độ phức tạp (CC): `2`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
   9 | def speaker_access_events_for_user(*, user):
  10 |     """Events on which ``user`` may see speaker information across every
  11 |     organiser they have team membership on."""
  12 |     if user.is_administrator:
  13 |         return Event.objects.all()
  14 | 
  15 |     teams = user.teams.all()
  16 |     submission_q = Q(
  17 |         organiser_id__in=teams.filter(
  18 |             can_change_submissions=True, all_events=True
  19 |         ).values_list("organiser_id", flat=True)
  20 |     ) | Q(
  21 |         pk__in=teams.filter(can_change_submissions=True, all_events=False).values_list(
  22 |             "limit_events", flat=True
  23 |         )
  24 |     )
  25 | 
  26 |     # Reviewer access: a non-track-limited reviewer team that does not force
  27 |     # hide speaker names, on an event whose active review phase allows showing
  28 |     # speaker names. Mirrors person.orga_list_speakerprofile when its reviewer
  29 |     # branch is taken.
  30 |     reviewer_teams = teams.filter(
  31 |         is_reviewer=True,
  32 |         can_change_submissions=False,
  33 |         limit_tracks__isnull=True,
  34 |         force_hide_speaker_names=False,
  35 |     )
  36 |     reviewer_event_pks = Event.objects.filter(
  37 |         Q(
  38 |             organiser_id__in=reviewer_teams.filter(all_events=True).values_list(
  39 |                 "organiser_id", flat=True
  40 |             )
  41 |         )
  42 |         | Q(
  43 |             pk__in=reviewer_teams.filter(all_events=False).values_list(
  44 |                 "limit_events", flat=True
  45 |             )
  46 |         ),
  47 |         review_phases__is_active=True,
  48 |         review_phases__can_see_speaker_names=True,
  49 |     ).values("pk")
  50 | 
  51 |     return Event.objects.filter(submission_q | Q(pk__in=reviewer_event_pks)).distinct()
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def speaker_access_events_for_user(*, user)`
- Đường dẫn import: `pretalx.event.domain.queries.team`
- Hàm/phương thức được gọi: `Event.objects.all`, `Event.objects.filter`, `Event.objects.filter(Q(organiser_id__in=reviewer_teams.filt…`, `Event.objects.filter(submission_q | Q(pk__in=reviewer_event…`, `Q`, `reviewer_teams.filter`, `reviewer_teams.filter(all_events=False).values_list`, `reviewer_teams.filter(all_events=True).values_list`, `teams.filter`, `teams.filter(can_change_submissions=True, all_events=False)…`, `teams.filter(can_change_submissions=True, all_events=True).…`, `user.teams.all`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db.models import Q`
  - `from pretalx.event.models import Event`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.event.domain.queries.team import speaker_access_events_for_user; speaker_access_events_for_user(...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: truy cập CSDL qua ORM/transaction (thay bằng stub): Event.objects.filter(Q(organiser_id__in=reviewer_teams.filt…, Event.objects.filter(submission_q | Q(pk__in=reviewer_event…, Event.objects.all, Q, Event.objects.filter | gọi trên tham số đầu vào (driver truyền đối tượng giả): user.teams.all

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

### V2-288 `speaker_access_events_for_user`
`event/domain/queries/team.py:9-51` · hàm · CC 2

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
