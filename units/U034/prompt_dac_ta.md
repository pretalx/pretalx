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
- Mã unit: `U034`
- Tên unit: `etag_cache_page`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/views/cache.py`, dòng `87`–`137` · Độ phức tạp (CC): `17`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  87 | def etag_cache_page(
  88 |     timeout,
  89 |     *,
  90 |     cache_alias=None,
  91 |     key_prefix=None,
  92 |     server_timeout=None,
  93 |     request=None,
  94 |     request_args=None,
  95 |     request_kwargs=None,
  96 |     handler=None,
  97 |     headers=None,
  98 | ):
  99 |     server_timeout = server_timeout or timeout
 100 |     requested_etag = get_requested_etag(request)
 101 |     if callable(key_prefix):
 102 |         key_prefix = key_prefix(request, *request_args, **request_kwargs)
 103 | 
 104 |     cache = caches[cache_alias or "default"]
 105 |     cache_key = get_cache_key(request, key_prefix, "GET", cache=cache_alias)
 106 |     etag_suffix = "_etag"
 107 |     current_etag = cache.get(f"{cache_key}{etag_suffix}") if cache_key else None
 108 | 
 109 |     if current_etag and requested_etag and current_etag != requested_etag:
 110 |         current_etag = None
 111 |     elif requested_etag and current_etag == requested_etag:
 112 |         return patched_response(HttpResponseNotModified(), timeout, headers=headers)
 113 | 
 114 |     if cache_key and (cached_response := cache.get(cache_key)):
 115 |         return patched_response(cached_response, timeout, headers=headers)
 116 | 
 117 |     response = cache_page(
 118 |         timeout=server_timeout, cache=cache_alias, key_prefix=key_prefix
 119 |     )(handler)(request, *request_args, **request_kwargs)
 120 |     if not should_cache(request, response):
 121 |         return patched_response(response, timeout, headers=headers)
 122 | 
 123 |     cache_key = cache_key or learn_cache_key(
 124 |         request, response, timeout, key_prefix, cache=cache_alias
 125 |     )
 126 | 
 127 |     if not current_etag:
 128 |         current_etag = get_etag(response)
 129 |         cache.set(f"{cache_key}{etag_suffix}", current_etag, timeout=server_timeout)
 130 | 
 131 |     # If an ETag was requested and we forgot about it, but now our response matches the
 132 |     # requested ETag, return 304
 133 |     if requested_etag and current_etag == requested_etag:
 134 |         return patched_response(HttpResponseNotModified(), timeout, headers=headers)
 135 | 
 136 |     response["ETag"] = f'"{current_etag}"'
 137 |     return patched_response(response, timeout, headers=headers)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def etag_cache_page(timeout, *, cache_alias=None, key_prefix=None, server_timeout=None, request=None, request_args=None, request_kwargs=None, handler=None, headers=None)`
- Đường dẫn import: `pretalx.common.views.cache`
- Hàm/phương thức được gọi: `HttpResponseNotModified`, `cache.get`, `cache.set`, `cache_page`, `cache_page(timeout=server_timeout, cache=cache_alias, key_p…`, `callable`, `get_cache_key`, `get_etag`, `get_requested_etag`, `key_prefix`, `learn_cache_key`, `patched_response`, `should_cache`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.core.cache import caches`
  - `from django.http import HttpResponseNotModified`
  - `from django.utils.cache import get_cache_key`
  - `from django.utils.cache import learn_cache_key`
  - `from django.views.decorators.cache import cache_page`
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

### U034 `etag_cache_page`
`common/views/cache.py:87-137` · hàm · CC 17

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
