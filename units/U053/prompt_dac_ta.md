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
- Mã unit: `U053`
- Tên unit: `EventDashboardView.get_attention_items`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/dashboard.py`, dòng `205`–`297` · Độ phức tạp (CC): `14`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 205 |     def get_attention_items(self, can_change_settings, counts):
 206 |         event = self.request.event
 207 |         items = []
 208 |         if can_change_settings and not event.is_public:
 209 |             items.append({"type": "live"})
 210 |         blocker = (
 211 |             access_code_blocker(event)
 212 |             if can_change_settings and event.cfp.is_open
 213 |             else None
 214 |         )
 215 |         if blocker == "track":
 216 |             items.append(
 217 |                 {
 218 |                     "text": _(
 219 |                         "Your CfP is open, but every track requires an access code, so nobody can submit a proposal without one."
 220 |                     ),
 221 |                     "url": event.cfp.urls.tracks,
 222 |                     "action": _("Tracks"),
 223 |                     "warning": True,
 224 |                 }
 225 |             )
 226 |         elif blocker:
 227 |             items.append(
 228 |                 {
 229 |                     "text": _(
 230 |                         "Your CfP is open, but nobody can submit a proposal without an access code."
 231 |                     ),
 232 |                     "url": event.cfp.urls.types,
 233 |                     "action": _("Session types"),
 234 |                     "warning": True,
 235 |                 }
 236 |             )
 237 |         if self.reviews_missing:
 238 |             items.append(
 239 |                 {
 240 |                     "count": self.reviews_missing,
 241 |                     "text": ngettext_lazy(
 242 |                         "proposal is waiting for your review",
 243 |                         "proposals are waiting for your review",
 244 |                         self.reviews_missing,
 245 |                     ),
 246 |                     "url": event.orga_urls.reviews,
 247 |                     "action": _("Review now"),
 248 |                 }
 249 |             )
 250 |         if counts["pending"]:
 251 |             states = "&".join(
 252 |                 f"state=pending_state__{state}"
 253 |                 for state, __ in SubmissionStates.choices
 254 |                 if state != SubmissionStates.DRAFT
 255 |             )
 256 |             items.append(
 257 |                 {
 258 |                     "count": counts["pending"],
 259 |                     "text": ngettext_lazy(
 260 |                         "submission has pending changes",
 261 |                         "submissions have pending changes",
 262 |                         counts["pending"],
 263 |                     ),
 264 |                     "url": event.orga_urls.submissions + f"?{states}",
 265 |                     "action": _("See changes"),
 266 |                 }
 267 |             )
 268 |         if counts["accepted"]:
 269 |             items.append(
 270 |                 {
 271 |                     "count": counts["accepted"],
 272 |                     "text": ngettext_lazy(
 273 |                         "session is still unconfirmed",
 274 |                         "sessions are still unconfirmed",
 275 |                         counts["accepted"],
 276 |                     ),
 277 |                     "url": event.orga_urls.submissions
 278 |                     + f"?state={SubmissionStates.ACCEPTED}",
 279 |                     "action": _("Show"),
 280 |                 }
 281 |             )
 282 |         if self.request.user.has_perm("mail.list_queuedmail", event):
 283 |             outbox_count = outbox_mails(event).count()
 284 |             if outbox_count:
 285 |                 items.append(
 286 |                     {
 287 |                         "count": outbox_count,
 288 |                         "text": ngettext_lazy(
 289 |                             "email is waiting in the outbox",
 290 |                             "emails are waiting in the outbox",
 291 |                             outbox_count,
 292 |                         ),
 293 |                         "url": event.orga_urls.outbox,
 294 |                         "action": _("Show"),
 295 |                     }
 296 |                 )
 297 |         return items
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def get_attention_items(self, can_change_settings, counts)`
- Đường dẫn import: `pretalx.orga.views.dashboard`
- Thuộc lớp: `EventDashboardView(EventPermissionRequired, TemplateView)`
- Thuộc tính `self` được đọc/gán: `self.request`, `self.reviews_missing`
- Hàm/phương thức được gọi: `'&'.join`, `_`, `access_code_blocker`, `items.append`, `ngettext_lazy`, `outbox_mails`, `outbox_mails(event).count`, `self.request.user.has_perm`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.translation import gettext_lazy as _`
  - `from django.utils.translation import ngettext_lazy`
  - `from pretalx.mail.domain.queries import outbox_mails`
  - `from pretalx.submission.domain.cfp import access_code_blocker`
  - `from pretalx.submission.models import SubmissionStates`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U053 `EventDashboardView.get_attention_items`
`orga/views/dashboard.py:205-297` · phương thức · CC 14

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
