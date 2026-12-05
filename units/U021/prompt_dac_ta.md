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
- Mã unit: `U021`
- Tên unit: `ApiPermission._has_permission`
- Loại: `phương thức`
- Vị trí: `src/pretalx/api/permissions.py`, dòng `29`–`85` · Độ phức tạp (CC): `19`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  29 |     def _has_permission(self, view, obj, request):
  30 |         """
  31 |         We check multiple levels of permissions:
  32 |         - Is the auth token active in the first place (not expired)
  33 |         - Does the auth token have access to the event
  34 |         - Does the auth token have access to the endpoint (with the method used)
  35 |         - Does the user have the required additional object-level permissions
  36 |         """
  37 |         event = getattr(request, "event", None)
  38 |         if token := request.auth:
  39 |             if event:
  40 |                 if not token.all_events and event not in token.limit_events.all():
  41 |                     return False
  42 |                 # Reviewers can only access the API if they are allowed to see
  43 |                 # speaker names in this phase / by their team settings — otherwise
  44 |                 # we can’t guarantee that ?expand= lookups won’t leak
  45 |                 # non-anonymised information.
  46 |                 if is_only_reviewer(request.user, event) and not can_view_speaker_names(
  47 |                     request.user, event
  48 |                 ):
  49 |                     return False
  50 |             elif (
  51 |                 organiser := getattr(request, "organiser", None)
  52 |             ) and not token.all_events:
  53 |                 # Organiser-level endpoints can only be reached if the token
  54 |                 # covers all existing events, either implicitly via all_events
  55 |                 # or explicitly by listing them all.
  56 |                 # If an organiser has no events yet, only tokens valid for
  57 |                 # all_events can be used for organiser-level endpoints.
  58 |                 coverage = organiser.events.aggregate(
  59 |                     total=Count("pk"),
  60 |                     uncovered=Count("pk", filter=~Q(pk__in=token.limit_events.all())),
  61 |                 )
  62 |                 if not coverage["total"] or coverage["uncovered"]:
  63 |                     return False
  64 |             endpoint = getattr(view, "endpoint", None)
  65 |             if endpoint:
  66 |                 permission_action = "retrieve" if view.action == "log" else view.action
  67 |                 if not token.has_endpoint_permission(endpoint, permission_action):
  68 |                     return False
  69 | 
  70 |         if view.detail and not obj:
  71 |             # Early out as DRF will check permissions on detail endpoints twice,
  72 |             # once without an object passed and once with.
  73 |             return True
  74 | 
  75 |         permission_object = self.get_permission_object(
  76 |             view, obj, request, detail=view.detail
  77 |         )
  78 |         permission_map = getattr(view, "permission_map", None) or {}
  79 |         # The log endpoint should behave like the retrieve endpoint
  80 |         permission_action = "retrieve" if view.action == "log" else view.action
  81 |         permission_required = permission_map.get(permission_action)
  82 |         if not permission_required:
  83 |             model_action = MODEL_PERMISSION_MAP.get(permission_action, view.action)
  84 |             permission_required = view.queryset.model.get_perm(model_action)
  85 |         return request.user.has_perm(permission_required, permission_object)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def _has_permission(self, view, obj, request)`
- Đường dẫn import: `pretalx.api.permissions`
- Thuộc lớp: `ApiPermission(BasePermission)`
- Thuộc tính `self` được đọc/gán: `self.get_permission_object`
- Hàm/phương thức được gọi: `Count`, `MODEL_PERMISSION_MAP.get`, `Q`, `can_view_speaker_names`, `getattr`, `is_only_reviewer`, `organiser.events.aggregate`, `permission_map.get`, `request.user.has_perm`, `self.get_permission_object`, `token.has_endpoint_permission`, `token.limit_events.all`, `view.queryset.model.get_perm`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db.models import Count`
  - `from django.db.models import Q`
  - `from pretalx.orga.rules import can_view_speaker_names`
  - `from pretalx.person.rules import is_only_reviewer`
- Phụ thuộc môi trường: Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U021 `ApiPermission._has_permission`
`api/permissions.py:29-85` · phương thức · CC 19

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
