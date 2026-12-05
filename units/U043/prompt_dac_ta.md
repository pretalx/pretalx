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
- Mã unit: `U043`
- Tên unit: `FrabJsonExporter._get_data`
- Loại: `phương thức`
- Vị trí: `src/pretalx/schedule/interfaces/exporters.py`, dòng `199`–`313` · Độ phức tạp (CC): `16`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 199 |     def _get_data(self, **kwargs):
 200 |         schedule = self.schedule
 201 |         return {
 202 |             "url": self.metadata["url"],
 203 |             "version": schedule.version,
 204 |             "base_url": self.metadata["base_url"],
 205 |             "conference": {
 206 |                 "acronym": self.event.slug,
 207 |                 "title": str(self.event.name),
 208 |                 "start": self.event.date_from.strftime("%Y-%m-%d"),
 209 |                 "end": self.event.date_to.strftime("%Y-%m-%d"),
 210 |                 "daysCount": self.event.duration,
 211 |                 "timeslot_duration": "00:05",
 212 |                 "time_zone_name": self.event.timezone,
 213 |                 "colors": {"primary": self.event.visible_primary_color},
 214 |                 "rooms": [
 215 |                     {
 216 |                         "name": str(room.name),
 217 |                         "slug": room.slug,
 218 |                         "guid": room.uuid,
 219 |                         "description": str(room.description) or None,
 220 |                         "capacity": room.capacity,
 221 |                     }
 222 |                     for room in self.export_rooms
 223 |                 ],
 224 |                 "tracks": [
 225 |                     {"name": str(track.name), "slug": track.slug, "color": track.color}
 226 |                     for track in self.event.tracks.all()
 227 |                 ],
 228 |                 "days": [
 229 |                     {
 230 |                         "index": day["index"],
 231 |                         "date": day["start"].strftime("%Y-%m-%d"),
 232 |                         "day_start": day["start"].astimezone(self.event.tz).isoformat(),
 233 |                         "day_end": day["end"].astimezone(self.event.tz).isoformat(),
 234 |                         "rooms": {
 235 |                             str(room["name"]): [
 236 |                                 {
 237 |                                     "guid": talk.uuid,
 238 |                                     "code": talk.submission.code,
 239 |                                     "id": talk.submission.id,
 240 |                                     "logo": (
 241 |                                         talk.submission.urls.image.full()
 242 |                                         if talk.submission.image
 243 |                                         else None
 244 |                                     ),
 245 |                                     "date": talk.local_start.isoformat(),
 246 |                                     "start": talk.local_start.strftime("%H:%M"),
 247 |                                     "end": talk.local_end.isoformat(),
 248 |                                     "duration": talk.export_duration,
 249 |                                     "room": str(room["name"]),
 250 |                                     "slug": talk.frab_slug,
 251 |                                     "url": talk.submission.urls.public.full(),
 252 |                                     "title": talk.submission.title,
 253 |                                     "subtitle": "",
 254 |                                     "track": (
 255 |                                         str(talk.submission.track.name)
 256 |                                         if talk.submission.track
 257 |                                         else None
 258 |                                     ),
 259 |                                     "type": str(talk.submission.submission_type.name),
 260 |                                     "language": talk.submission.content_locale,
 261 |                                     "abstract": talk.submission.abstract,
 262 |                                     "description": talk.submission.description,
 263 |                                     "recording_license": "",
 264 |                                     "do_not_record": talk.submission.do_not_record,
 265 |                                     "persons": [
 266 |                                         {
 267 |                                             "code": person.code,
 268 |                                             "name": person.get_display_name(),
 269 |                                             "avatar": (
 270 |                                                 person.profile_picture.get_avatar_url(
 271 |                                                     event=self.event
 272 |                                                 )
 273 |                                                 if person.profile_picture_id
 274 |                                                 and self.event.cfp.request_avatar
 275 |                                                 else None
 276 |                                             ),
 277 |                                             "biography": person.biography,
 278 |                                             "public_name": person.get_display_name(),  # deprecated
 279 |                                             "guid": person.guid,
 280 |                                             "url": person.urls.public.full(),
 281 |                                         }
 282 |                                         for person in talk.submission.sorted_speakers
 283 |                                     ],
 284 |                                     "links": [
 285 |                                         {
 286 |                                             "title": resource.description,
 287 |                                             "url": resource.link,
 288 |                                             "type": "related",
 289 |                                         }
 290 |                                         for resource in talk.submission.public_resources
 291 |                                         if resource.link
 292 |                                     ],
 293 |                                     "feedback_url": talk.submission.urls.feedback.full(),
 294 |                                     "origin_url": talk.submission.urls.public.full(),
 295 |                                     "attachments": [
 296 |                                         {
 297 |                                             "title": resource.description,
 298 |                                             "url": resource.resource.url,
 299 |                                             "type": "related",
 300 |                                         }
 301 |                                         for resource in talk.submission.public_resources
 302 |                                         if not resource.link
 303 |                                     ],
 304 |                                 }
 305 |                                 for talk in room["talks"]
 306 |                             ]
 307 |                             for room in day["rooms"]
 308 |                         },
 309 |                     }
 310 |                     for day in self.data
 311 |                 ],
 312 |             },
 313 |         }
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def _get_data(self, **kwargs)`
- Đường dẫn import: `pretalx.schedule.interfaces.exporters`
- Thuộc lớp: `FrabJsonExporter(ScheduleData)`
- Thuộc tính `self` được đọc/gán: `self.data`, `self.event`, `self.export_rooms`, `self.metadata`, `self.schedule`
- Hàm/phương thức được gọi: `day['end'].astimezone`, `day['end'].astimezone(self.event.tz).isoformat`, `day['start'].astimezone`, `day['start'].astimezone(self.event.tz).isoformat`, `day['start'].strftime`, `person.get_display_name`, `person.profile_picture.get_avatar_url`, `person.urls.public.full`, `self.event.date_from.strftime`, `self.event.date_to.strftime`, `self.event.tracks.all`, `str`, `talk.local_end.isoformat`, `talk.local_start.isoformat`, `talk.local_start.strftime`, `talk.submission.urls.feedback.full`, `talk.submission.urls.image.full`, `talk.submission.urls.public.full`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U043 `FrabJsonExporter._get_data`
`schedule/interfaces/exporters.py:199-313` · phương thức · CC 16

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
