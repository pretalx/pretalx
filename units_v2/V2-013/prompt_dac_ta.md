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
- Mã unit: `V2-013`
- Tên unit: `TalkSlotViewSet.get_queryset`
- Loại: `phương thức`
- Vị trí: `src/pretalx/api/views/schedule.py`, dòng `312`–`379` · Độ phức tạp (CC): `10`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 312 |     def get_queryset(self):
 313 |         if not self.event:
 314 |             return self.queryset
 315 | 
 316 |         if self.is_orga:
 317 |             queryset = TalkSlot.objects.filter(schedule__event=self.event)
 318 |         else:
 319 |             queryset = public_talk_slots(self.event)
 320 |         queryset = queryset.select_related("room", "schedule")
 321 |         expand = self.request.query_params.get("expand", "")
 322 |         submission_expanded = any(
 323 |             f.strip() == "submission" or f.strip().startswith("submission.")
 324 |             for f in expand.split(",")
 325 |         )
 326 |         if self.action == "list":
 327 |             submission_qs = Submission.objects.all()
 328 |             if not submission_expanded:
 329 |                 submission_qs = submission_qs.only(
 330 |                     "code", "duration", "submission_type", "event"
 331 |                 )
 332 |             else:
 333 |                 submission_qs = submission_qs.select_related(
 334 |                     "event", "submission_type", "track"
 335 |                 )
 336 |             queryset = queryset.prefetch_related(
 337 |                 Prefetch("submission", queryset=submission_qs),
 338 |                 "submission__event",
 339 |                 "schedule__event",
 340 |             )
 341 |         else:
 342 |             queryset = queryset.select_related(
 343 |                 "submission",
 344 |                 "submission__event",
 345 |                 "submission__submission_type",
 346 |                 "submission__track",
 347 |                 "schedule__event",
 348 |             )
 349 | 
 350 |         if submission_expanded:
 351 |             queryset = queryset.prefetch_related(
 352 |                 sorted_speakers_prefetch("submission__"),
 353 |                 "submission__tags",
 354 |                 "submission__resources",
 355 |             )
 356 |         if fields := self.check_expanded_fields(
 357 |             "submission.track", "submission.submission_type"
 358 |         ):
 359 |             fields = [f.replace(".", "__") for f in fields]
 360 |             if self.action == "list":
 361 |                 queryset = queryset.prefetch_related(*fields)
 362 |             else:
 363 |                 queryset = queryset.select_related(*fields)
 364 | 
 365 |         if self.action != "list":
 366 |             return queryset
 367 | 
 368 |         # In the list view, fall back to filtering by current schedule if there is no
 369 |         # other filter present.
 370 |         # If there is no current schedule, that means an empty response.
 371 |         filter_params = self.filterset_class.get_fields().keys()
 372 |         is_any_filter_active = any(
 373 |             param in self.request.query_params for param in filter_params
 374 |         )
 375 | 
 376 |         if not is_any_filter_active:
 377 |             queryset = queryset.filter(schedule=self.event.current_schedule)
 378 | 
 379 |         return queryset
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def get_queryset(self)`
- Đường dẫn import: `pretalx.api.views.schedule`
- Thuộc lớp: `TalkSlotViewSet(PretalxViewSetMixin, mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.ListModelMixin, viewsets.GenericViewSet)`
- Thuộc tính `self` được đọc/gán: `self.action`, `self.check_expanded_fields`, `self.event`, `self.filterset_class`, `self.is_orga`, `self.queryset`, `self.request`
- Hàm/phương thức được gọi: `Prefetch`, `Submission.objects.all`, `TalkSlot.objects.filter`, `any`, `expand.split`, `f.replace`, `f.strip`, `f.strip().startswith`, `public_talk_slots`, `queryset.filter`, `queryset.prefetch_related`, `queryset.select_related`, `self.check_expanded_fields`, `self.filterset_class.get_fields`, `self.filterset_class.get_fields().keys`, `self.request.query_params.get`, `sorted_speakers_prefetch`, `submission_qs.only`, `submission_qs.select_related`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db.models import Prefetch`
  - `from pretalx.schedule.domain.queries.schedule import public_talk_slots`
  - `from pretalx.schedule.models import TalkSlot`
  - `from pretalx.submission.domain.queries.submission import sorted_speakers_prefetch`
  - `from pretalx.submission.models import Submission`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.api.views.schedule import TalkSlotViewSet; TalkSlotViewSet.get_queryset(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): public_talk_slots, sorted_speakers_prefetch | truy cập CSDL qua ORM/transaction (thay bằng stub): TalkSlot.objects.filter, Submission.objects.all, Prefetch | phương thức/thuộc tính của self/cls (đối tượng giả): self.request.query_params.get, self.filterset_class.get_fields().keys, self.check_expanded_fields, self.filterset_class.get_fields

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

### V2-013 `TalkSlotViewSet.get_queryset`
`api/views/schedule.py:312-379` · phương thức · CC 10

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
