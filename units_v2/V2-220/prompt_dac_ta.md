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
- Mã unit: `V2-220`
- Tên unit: `ScheduleViewSet.redirect_version`
- Loại: `phương thức`
- Vị trí: `src/pretalx/api/views/schedule.py`, dòng `143`–`156` · Độ phức tạp (CC): `2`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 118 |     @extend_schema(
 119 |         summary="Get schedule URL by version",
 120 |         description="This endpoint returns a plain string URL for a specific schedule using its version name (e.g., '1.0', 'My Release') instead of its numeric ID. You have to pass either a version or request the latest version. Returns an empty string if the schedule is not found or not accessible.",
 121 |         parameters=[
 122 |             OpenApiParameter(
 123 |                 name="latest",
 124 |                 type=bool,
 125 |                 location=OpenApiParameter.QUERY,
 126 |                 required=False,
 127 |                 description="Pass this parameter to get the URL for the current schedule.",
 128 |             ),
 129 |             OpenApiParameter(
 130 |                 name="version",
 131 |                 type=str,
 132 |                 location=OpenApiParameter.QUERY,
 133 |                 required=False,
 134 |                 description="The version string/name of the schedule (e.g., '1.0', 'Final Version').",
 135 |             ),
 136 |         ],
 137 |         responses={
 138 |             200: OpenApiResponse(description="Returns a plain text URL"),
 139 |             404: OpenApiResponse(description="Schedule not found or not accessible"),
 140 |         },
 141 |     )
 142 |     @action(detail=False, url_path="by-version")
 143 |     def redirect_version(self, request, event):
 144 |         version = (
 145 |             "latest"
 146 |             if request.query_params.get("latest")
 147 |             else request.query_params.get("version")
 148 |         )
 149 |         schedule = get_schedule(self.event, version)
 150 |         if not schedule or not self.has_perm("view", schedule):
 151 |             raise Http404
 152 |         redirect_url = reverse(
 153 |             "api:schedule-detail", kwargs={"event": event, "pk": schedule.pk}
 154 |         )
 155 |         full_url = request.build_absolute_uri(redirect_url)
 156 |         return HttpResponse(full_url, content_type="text/plain")
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def redirect_version(self, request, event)`
- Đường dẫn import: `pretalx.api.views.schedule`
- Decorator: `extend_schema(summary='Get schedule URL by version', description="This endpoint returns a plain string URL for a specific schedule using its version name (e.g., '1.0', 'My Release') instead of its numeric ID. You have to pass either a version or request the latest version. Returns an empty string if the schedule is not found or not accessible.", parameters=[OpenApiParameter(name='latest', type=bool, location=OpenApiParameter.QUERY, required=False, description='Pass this parameter to get the URL for the current schedule.'), OpenApiParameter(name='version', type=str, location=OpenApiParameter.QUERY, required=False, description="The version string/name of the schedule (e.g., '1.0', 'Final Version').")], responses={200: OpenApiResponse(description='Returns a plain text URL'), 404: OpenApiResponse(description='Schedule not found or not accessible')}), action(detail=False, url_path='by-version')`
- Thuộc lớp: `ScheduleViewSet(PretalxViewSetMixin, viewsets.ReadOnlyModelViewSet)`
- Thuộc tính `self` được đọc/gán: `self.event`, `self.has_perm`
- Hàm/phương thức được gọi: `HttpResponse`, `OpenApiParameter`, `OpenApiResponse`, `action`, `extend_schema`, `get_schedule`, `request.build_absolute_uri`, `request.query_params.get`, `reverse`, `self.has_perm`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.http import Http404`
  - `from django.http import HttpResponse`
  - `from django.urls import reverse`
  - `from pretalx.api.documentation import OpenApiParameter`
  - `from pretalx.api.documentation import OpenApiResponse`
  - `from pretalx.api.documentation import extend_schema`
  - `from pretalx.schedule.domain.queries.schedule import get_schedule`
  - `from rest_framework.decorators import action`
- Phụ thuộc môi trường: Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.api.views.schedule import ScheduleViewSet; ScheduleViewSet.redirect_version(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): extend_schema, get_schedule, OpenApiParameter, OpenApiResponse | phương thức/thuộc tính của self/cls (đối tượng giả): self.has_perm | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.build_absolute_uri, request.query_params.get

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

### V2-220 `ScheduleViewSet.redirect_version`
`api/views/schedule.py:143-156` · phương thức · CC 2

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
