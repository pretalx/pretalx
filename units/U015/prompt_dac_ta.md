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
- Mã unit: `U015`
- Tên unit: `nav_typeahead`
- Loại: `hàm`
- Vị trí: `src/pretalx/orga/views/typeahead.py`, dòng `84`–`224` · Độ phức tạp (CC): `22`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  83 | @scopes_disabled()
  84 | def nav_typeahead(request):
  85 |     organiser = request.GET.get("organiser")
  86 |     query = json.dumps(str(request.GET.get("query", "")))[1:-1]
  87 |     page = 1
  88 |     with suppress(ValueError):
  89 |         page = int(request.GET.get("page", "1"))
  90 | 
  91 |     qs_events = (
  92 |         request.user.get_events_with_any_permission()
  93 |         .filter(
  94 |             Q(name__icontains=query)
  95 |             | Q(slug__icontains=query)
  96 |             | Q(custom_domain__icontains=query)
  97 |             | Q(organiser__name__icontains=query)
  98 |             | Q(organiser__slug__icontains=query)
  99 |         )
 100 |         .select_related("organiser")
 101 |         .order_by("-date_from")
 102 |     )
 103 | 
 104 |     if not query:
 105 |         events = []
 106 |         for event in qs_events[:6]:
 107 |             serialized = serialize_event(event)
 108 |             serialized.pop("exact", None)
 109 |             events.append(serialized)
 110 |         return JsonResponse(
 111 |             {
 112 |                 "results": events[:5],
 113 |                 "has_more_events": len(events) > 5,
 114 |                 "pagination": {"more": False},
 115 |             }
 116 |         )
 117 | 
 118 |     show_user = (
 119 |         request.user.email and query.lower() in request.user.email.lower()
 120 |     ) or (request.user.name and query.lower() in request.user.name.lower())
 121 | 
 122 |     qs_orga = (
 123 |         Organiser.objects.filter(
 124 |             pk__in=request.user.teams.values_list("organiser", flat=True)
 125 |         )
 126 |         .annotate(n_events=Count("events"))
 127 |         .order_by("-n_events")
 128 |     )
 129 |     if organiser and show_user:
 130 |         qs_orga = qs_orga.filter(
 131 |             Q(name__icontains=query) | Q(slug__icontains=query) | Q(pk=organiser)
 132 |         )
 133 |     else:
 134 |         qs_orga = qs_orga.filter(Q(name__icontains=query) | Q(slug__icontains=query))
 135 | 
 136 |     if organiser:
 137 |         organiser = qs_orga.filter(pk=organiser).first()
 138 | 
 139 |     qs_submissions = Submission.objects.none()
 140 |     qs_speakers = SpeakerProfile.objects.none()
 141 |     if len(query) >= 3:
 142 |         # Submission search is restricted to events the user can change
 143 |         # submissions on. Reviewer events are intentionally excluded, since
 144 |         # track-limited reviewers must not see submissions outside their
 145 |         # tracks and the typeahead does not filter by track.
 146 |         submission_events = request.user.get_events_for_permission(
 147 |             can_change_submissions=True
 148 |         )
 149 |         if submission_events:
 150 |             qs_submissions = (
 151 |                 Submission.objects.filter(
 152 |                     Q(title__icontains=query) | Q(code__istartswith=query),
 153 |                     event__in=submission_events,
 154 |                 )
 155 |                 .select_related("event")
 156 |                 .order_by()
 157 |             )
 158 | 
 159 |         # Speaker search uses the same access logic as the organiser-level
 160 |         # speaker list, which includes reviewer events when the user has
 161 |         # explicit speakerprofile listing permission and skips track-limited
 162 |         # reviewer teams. The helper returns a subquery-only queryset; we let
 163 |         # it embed lazily into ``event__in`` rather than evaluating it here.
 164 |         qs_speakers = (
 165 |             SpeakerProfile.objects.filter(
 166 |                 Q(effective_name__icontains=query)
 167 |                 | Q(effective_email__iexact=query)
 168 |                 | Q(user__code__istartswith=query)
 169 |                 | Q(code__istartswith=query),
 170 |                 event__in=speaker_access_events_for_user(user=request.user),
 171 |             )
 172 |             .annotate(
 173 |                 has_submission=Exists(
 174 |                     Submission.objects.filter(
 175 |                         event=OuterRef("event"), speakers=OuterRef("pk")
 176 |                     )
 177 |                 )
 178 |             )
 179 |             .filter(has_submission=True)
 180 |             .select_related("event", "user")
 181 |             .order_by()
 182 |         )
 183 | 
 184 |     qs_users = User.objects.none()
 185 |     if request.user.is_administrator:
 186 |         qs_users = User.objects.filter(
 187 |             Q(name__icontains=query)
 188 |             | Q(email__icontains=query)
 189 |             | Q(code__istartswith=query)
 190 |         ).order_by("email")
 191 | 
 192 |     pagesize = 20
 193 |     offset = (page - 1) * pagesize
 194 |     results = (
 195 |         ([serialize_user(request.user)] if show_user else [])
 196 |         + [serialize_orga(e, query) for e in qs_orga[offset : offset + pagesize]]
 197 |         + [serialize_event(e, query) for e in qs_events[offset : offset + pagesize]]
 198 |         + [
 199 |             serialize_submission(e, query)
 200 |             for e in qs_submissions[offset : offset + pagesize]
 201 |         ]
 202 |         + [serialize_admin_user(e, query) for e in qs_users[offset : offset + pagesize]]
 203 |         + [serialize_speaker(e, query) for e in qs_speakers[offset : offset + pagesize]]
 204 |     )
 205 | 
 206 |     if show_user and organiser:
 207 |         current_organiser = serialize_orga(organiser, query)
 208 |         if current_organiser in results:
 209 |             results.remove(current_organiser)
 210 |         results.insert(1, current_organiser)
 211 | 
 212 |     results.sort(key=lambda result: not result.get("exact"))
 213 |     for result in results:
 214 |         result.pop("exact", None)
 215 | 
 216 |     total = (
 217 |         qs_orga.count()
 218 |         + qs_events.count()
 219 |         + qs_submissions.count()
 220 |         + qs_users.count()
 221 |         + qs_speakers.count()
 222 |     )
 223 |     doc = {"results": results, "pagination": {"more": total >= (offset + pagesize)}}
 224 |     return JsonResponse(doc)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def nav_typeahead(request)`
- Đường dẫn import: `pretalx.orga.views.typeahead`
- Decorator: `scopes_disabled()`
- Hàm/phương thức được gọi: `Count`, `Exists`, `JsonResponse`, `Organiser.objects.filter`, `Organiser.objects.filter(pk__in=request.user.teams.values_l…`, `OuterRef`, `Q`, `SpeakerProfile.objects.filter`, `SpeakerProfile.objects.filter(Q(effective_name__icontains=q…`, `SpeakerProfile.objects.none`, `Submission.objects.filter`, `Submission.objects.filter(Q(title__icontains=query) | Q(cod…`, `Submission.objects.none`, `User.objects.filter`, `User.objects.filter(Q(name__icontains=query) | Q(email__ico…`, `User.objects.none`, `events.append`, `int`, `json.dumps`, `len`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from contextlib import suppress`
  - `from django.db.models import Count`
  - `from django.db.models import Exists`
  - `from django.db.models import OuterRef`
  - `from django.db.models import Q`
  - `from django.http import JsonResponse`
  - `from django_scopes import scopes_disabled`
  - `from pretalx.event.domain.queries.team import speaker_access_events_for_user`
  - `from pretalx.event.models import Organiser`
  - `from pretalx.person.models import SpeakerProfile`
  - `from pretalx.person.models import User`
  - `from pretalx.submission.models import Submission`
  - `import json`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U015 `nav_typeahead`
`orga/views/typeahead.py:84-224` · hàm · CC 22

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
