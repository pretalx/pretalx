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
- Mã unit: `U089`
- Tên unit: `EventMiddleware._handle_domain`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/middleware/event.py`, dòng `186`–`228` · Độ phức tạp (CC): `11`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 186 |     def _handle_domain(self, request, url, host):
 187 |         if url.url_name in ANY_DOMAIN_ALLOWED or request.path.startswith("/api/"):
 188 |             return None
 189 | 
 190 |         default_domain, default_port = split_domain_port(settings.SITE_NETLOC)
 191 |         on_default_domain = (
 192 |             request.host == default_domain and request.port == default_port
 193 |         )
 194 |         # Debug and local hosts count as default domains
 195 |         request.uses_custom_domain = (
 196 |             not on_default_domain
 197 |             and not settings.DEBUG
 198 |             and request.host not in LOCAL_HOST_NAMES
 199 |         )
 200 | 
 201 |         if request.event:
 202 |             return self._handle_event_domain(request)
 203 | 
 204 |         if not request.uses_custom_domain:
 205 |             # Non-event requests on default domains or debug/local domains are fine
 206 |             return None
 207 | 
 208 |         if request.path.startswith("/orga"):
 209 |             # Non-event orga pages belong on the main domain.
 210 |             return redirect(urljoin(settings.SITE_URL, request.get_full_path()))
 211 | 
 212 |         if events := events_for_custom_domain(
 213 |             request.scheme, host, domain=request.host
 214 |         ):
 215 |             # Non-event page on custom domain is redirected to most recent event if possible
 216 |             request.custom_domain_events = events
 217 |             public_event = events.filter(is_public=True).first()
 218 |             if public_event:
 219 |                 return redirect(public_event.urls.base.full())
 220 |             # Events exist, but no public ones. We accept leaking the domain (which
 221 |             # we do anyways by serving a cert) and show the start page instead of
 222 |             # confusing organisers with a 404.
 223 |             return None
 224 | 
 225 |         # No event given, and we do not know the host requested. This should never happen,
 226 |         # as the web server should not have forwarded this request (and provided a cert
 227 |         # for it) without knowing it lives here; but caching and races can still happen.
 228 |         raise DisallowedHost(f"Unknown host: {host}")
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def _handle_domain(self, request, url, host)`
- Đường dẫn import: `pretalx.common.middleware.event`
- Thuộc lớp: `EventMiddleware(object)`
- Hàm khởi tạo của lớp: `def __init__(self, get_response)`
- Thuộc tính `self` được đọc/gán: `self._handle_event_domain`
- Hàm/phương thức được gọi: `DisallowedHost`, `events.filter`, `events.filter(is_public=True).first`, `events_for_custom_domain`, `public_event.urls.base.full`, `redirect`, `request.get_full_path`, `request.path.startswith`, `self._handle_event_domain`, `split_domain_port`, `urljoin`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.conf import settings`
  - `from django.core.exceptions import DisallowedHost`
  - `from django.http.request import split_domain_port`
  - `from django.shortcuts import redirect`
  - `from pretalx.event.domain.queries.event import events_for_custom_domain`
  - `from urllib.parse import urljoin`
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

### U089 `EventMiddleware._handle_domain`
`common/middleware/event.py:186-228` · phương thức · CC 11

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
