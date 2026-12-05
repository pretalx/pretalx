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
- Mã unit: `V2-089`
- Tên unit: `TalkUpdate.patch`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/schedule.py`, dòng `385`–`415` · Độ phức tạp (CC): `5`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 385 |     def patch(self, request, event, pk):
 386 |         talk = self.get_object()
 387 |         data = json.loads(request.body.decode())
 388 |         if data.get("start"):
 389 |             pk = data.get("room") or getattr(talk.room, "pk", None)
 390 |             room = request.event.rooms.visible().filter(pk=pk).first()
 391 |             if not room:
 392 |                 return JsonResponse({"error": "Room unavailable."}, status=400)
 393 |             move_slot(
 394 |                 talk,
 395 |                 dt.datetime.fromisoformat(data["start"]),
 396 |                 room=room,
 397 |                 end=dt.datetime.fromisoformat(data["end"]) if data.get("end") else None,
 398 |                 duration=int(data["duration"]) if data.get("duration") else None,
 399 |             )
 400 |             if not talk.submission:
 401 |                 new_description = LazyI18nString(data.get("title", ""))
 402 |                 if str(new_description):
 403 |                     talk.description = new_description
 404 |                     talk.save(update_fields=["description", "updated"])
 405 |             talk = self.get_object()
 406 |         else:
 407 |             unschedule_slot(talk)
 408 | 
 409 |         with_speakers = self.request.event.cfp.request_availabilities
 410 |         warnings = get_talk_warnings(talk.schedule, talk, with_speakers=with_speakers)
 411 |         task_update_unreleased_schedule_changes.apply_async(
 412 |             kwargs={"event": request.event.slug}
 413 |         )
 414 | 
 415 |         return JsonResponse(serialize_slot(talk, warnings=warnings))
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def patch(self, request, event, pk)`
- Đường dẫn import: `pretalx.orga.views.schedule`
- Thuộc lớp: `TalkUpdate(PermissionRequired, View)`
- Thuộc tính `self` được đọc/gán: `self.get_object`, `self.request`
- Hàm/phương thức được gọi: `JsonResponse`, `LazyI18nString`, `data.get`, `dt.datetime.fromisoformat`, `get_talk_warnings`, `getattr`, `int`, `json.loads`, `move_slot`, `request.body.decode`, `request.event.rooms.visible`, `request.event.rooms.visible().filter`, `request.event.rooms.visible().filter(pk=pk).first`, `self.get_object`, `serialize_slot`, `str`, `talk.save`, `task_update_unreleased_schedule_changes.apply_async`, `unschedule_slot`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.http import JsonResponse`
  - `from i18nfield.strings import LazyI18nString`
  - `from pretalx.schedule.domain.slot import move_slot`
  - `from pretalx.schedule.domain.slot import unschedule_slot`
  - `from pretalx.schedule.domain.warnings import get_talk_warnings`
  - `from pretalx.schedule.tasks import task_update_unreleased_schedule_changes`
  - `import datetime as dt`
  - `import json`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.orga.views.schedule import TalkUpdate; TalkUpdate.patch(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): get_talk_warnings, task_update_unreleased_schedule_changes.apply_async, move_slot, unschedule_slot | hàm/lớp/biến cùng module (thay bằng stub): serialize_slot | phương thức/thuộc tính của self/cls (đối tượng giả): self.get_object | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.body.decode, request.event.rooms.visible().filter(pk=pk).first, request.event.rooms.visible().filter, request.event.rooms.visible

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

### V2-089 `TalkUpdate.patch`
`orga/views/schedule.py:385-415` · phương thức · CC 5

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
