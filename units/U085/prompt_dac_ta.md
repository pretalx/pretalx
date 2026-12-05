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
- Mã unit: `U085`
- Tên unit: `widget_data`
- Loại: `hàm`
- Vị trí: `src/pretalx/agenda/views/widget.py`, dòng `85`–`127` · Độ phức tạp (CC): `11`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  74 | @conditional_cache_page(
  75 |     60,
  76 |     key_prefix=version_prefix,
  77 |     condition=is_public_and_versioned,
  78 |     server_timeout=5 * 60,
  79 |     headers={
  80 |         "Access-Control-Allow-Headers": "authorization,content-type",
  81 |         "Access-Control-Allow-Origin": "*",
  82 |     },
  83 | )
  84 | @csp_exempt()
  85 | def widget_data(request, event, version=None):
  86 |     # Caching this page is tricky: We need the user to occasionally
  87 |     # ask for new data, and we definitely need to give them new data on schedule
  88 |     # release. This is because some information can change at any time, not just
  89 |     # in a new schedule version (like talk titles, speaker info etc).
  90 |     # So we:
  91 |     #  - tell the user a relatively short cache time that is safe to completely
  92 |     #    ignore new data for (1 minute)
  93 |     #  - simultaneously build a server-side cache that is invalidated on schedule
  94 |     #    release (by using the schedule version as key prefix), and that we keep
  95 |     #    around for a longer time (5 minutes), and that will be used for all users
  96 |     #  - also save a checksum of this server-side cache, and hand it to the client
  97 |     #    as an eTag, so they can ask for new data without it being too expensive
  98 |     #    on the server side
  99 |     # All this can ONLY take place if the schedule *has* a version (never caching
 100 |     # the WIP schedule page), and if anonymous users can see the schedule.
 101 |     event = request.event
 102 |     if request.method == "OPTIONS":
 103 |         response = JsonResponse({})
 104 |         response["Access-Control-Allow-Origin"] = "*"
 105 |         response["Access-Control-Allow-Headers"] = "authorization,content-type"
 106 |         return response
 107 |     if not has_event_access_perm(request, "schedule.view_widget_schedule", event):
 108 |         raise Http404
 109 | 
 110 |     version = version or request.GET.get("v") or ""
 111 |     schedule = None
 112 |     if version and version == "wip":
 113 |         if not has_event_access_perm(request, "schedule.orga_view_schedule", event):
 114 |             raise Http404
 115 |         schedule = request.event.wip_schedule
 116 |     elif version:
 117 |         schedule = event.schedules.filter(version__iexact=version).first()
 118 | 
 119 |     schedule = schedule or event.current_schedule
 120 |     if not schedule:
 121 |         raise Http404
 122 | 
 123 |     result = build_widget_data(schedule, all_talks=not schedule.version)
 124 |     response = JsonResponse(result, encoder=I18nJSONEncoder)
 125 |     response["Access-Control-Allow-Headers"] = "authorization,content-type"
 126 |     response["Access-Control-Allow-Origin"] = "*"
 127 |     return response
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def widget_data(request, event, version=None)`
- Đường dẫn import: `pretalx.agenda.views.widget`
- Decorator: `conditional_cache_page(60, key_prefix=version_prefix, condition=is_public_and_versioned, server_timeout=5 * 60, headers={'Access-Control-Allow-Headers': 'authorization,content-type', 'Access-Control-Allow-Origin': '*'}), csp_exempt()`
- Hàm/phương thức được gọi: `JsonResponse`, `build_widget_data`, `conditional_cache_page`, `csp_exempt`, `event.schedules.filter`, `event.schedules.filter(version__iexact=version).first`, `has_event_access_perm`, `request.GET.get`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from csp.decorators import csp_exempt`
  - `from django.http import Http404`
  - `from django.http import JsonResponse`
  - `from i18nfield.utils import I18nJSONEncoder`
  - `from pretalx.common.views.cache import conditional_cache_page`
  - `from pretalx.common.views.mixins import has_event_access_perm`
  - `from pretalx.schedule.interfaces.widget import build_widget_data`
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

### U085 `widget_data`
`agenda/views/widget.py:85-127` · hàm · CC 11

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
