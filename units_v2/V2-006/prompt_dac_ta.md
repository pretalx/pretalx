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
- Mã unit: `V2-006`
- Tên unit: `WriteSessionMailForm.clean`
- Loại: `phương thức`
- Vị trí: `src/pretalx/mail/interfaces/forms/compose.py`, dòng `169`–`248` · Độ phức tạp (CC): `13`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 169 |     def clean(self):
 170 |         cleaned_data = super().clean()
 171 |         added_submissions = cleaned_data.get("submissions")
 172 |         added_speakers = cleaned_data.get("speakers")
 173 | 
 174 |         if not self.has_filters and not added_submissions and not added_speakers:
 175 |             raise forms.ValidationError(
 176 |                 _(
 177 |                     "Please select at least one filter or specific proposals/speakers as recipients."
 178 |                 )
 179 |             )
 180 | 
 181 |         if self.has_filters:
 182 |             submissions = self.filtered_submissions.select_related(
 183 |                 "track", "submission_type"
 184 |             ).with_sorted_speakers()
 185 |         else:
 186 |             submissions = self.event.submissions.none()
 187 | 
 188 |         if added_submissions:
 189 |             specific_submissions = (
 190 |                 self.event.submissions.filter(code__in=added_submissions)
 191 |                 .select_related("track", "submission_type")
 192 |                 .with_sorted_speakers()
 193 |             )
 194 |             submissions = submissions | specific_submissions
 195 | 
 196 |         current_schedule = self.event.current_schedule
 197 |         if current_schedule:
 198 |             submissions = submissions.prefetch_related(
 199 |                 Prefetch(
 200 |                     "slots",
 201 |                     queryset=current_schedule.talks.filter(
 202 |                         is_visible=True
 203 |                     ).select_related("room"),
 204 |                     to_attr="current_schedule_slots",
 205 |                 )
 206 |             )
 207 | 
 208 |         result = []
 209 |         for submission in submissions:
 210 |             submission.event = self.event
 211 |             slots = getattr(submission, "current_schedule_slots", None) or []
 212 |             if slots:
 213 |                 for slot in slots:
 214 |                     result.extend(
 215 |                         {"submission": submission, "slot": slot, "speaker": speaker}
 216 |                         for speaker in submission.sorted_speakers
 217 |                     )
 218 |             else:
 219 |                 result.extend(
 220 |                     {"submission": submission, "speaker": speaker}
 221 |                     for speaker in submission.sorted_speakers
 222 |                 )
 223 |         if added_speakers:
 224 |             result.extend({"speaker": speaker} for speaker in added_speakers)
 225 | 
 226 |         narrowing = cleaned_data.get("managed_recipients")
 227 |         match narrowing:
 228 |             case "exclude":
 229 |                 result = [entry for entry in result if entry["speaker"].user_id]
 230 |             case "only":
 231 |                 result = [entry for entry in result if not entry["speaker"].user_id]
 232 |         self._recipients = result
 233 | 
 234 |         seen = set()
 235 |         self.unreachable_recipients = []
 236 |         for entry in result:
 237 |             speaker = entry["speaker"]
 238 |             if speaker.pk not in seen and not speaker.effective_email:
 239 |                 self.unreachable_recipients.append(speaker)
 240 |             seen.add(speaker.pk)
 241 | 
 242 |         self.submissionless_placeholder_recipients = (
 243 |             self._submissionless_placeholder_recipients(cleaned_data, result)
 244 |         )
 245 |         self.account_link_placeholders, self.account_link_recipients = (
 246 |             self._account_link_warning(cleaned_data, result)
 247 |         )
 248 |         return cleaned_data
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def clean(self)`
- Đường dẫn import: `pretalx.mail.interfaces.forms.compose`
- Thuộc lớp: `WriteSessionMailForm(WriteMailBaseForm)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, event, filtered_submissions=None, has_filters=False, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self._account_link_warning`, `self._recipients`, `self._submissionless_placeholder_recipients`, `self.account_link_placeholders`, `self.account_link_recipients`, `self.event`, `self.filtered_submissions`, `self.has_filters`, `self.submissionless_placeholder_recipients`, `self.unreachable_recipients`
- Hàm/phương thức được gọi: `Prefetch`, `_`, `cleaned_data.get`, `current_schedule.talks.filter`, `current_schedule.talks.filter(is_visible=True).select_relat…`, `forms.ValidationError`, `getattr`, `result.extend`, `seen.add`, `self._account_link_warning`, `self._submissionless_placeholder_recipients`, `self.event.submissions.filter`, `self.event.submissions.filter(code__in=added_submissions).s…`, `self.event.submissions.none`, `self.filtered_submissions.select_related`, `self.filtered_submissions.select_related('track', 'submissi…`, `self.unreachable_recipients.append`, `set`, `submissions.prefetch_related`, `super`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django import forms`
  - `from django.db.models import Prefetch`
  - `from django.utils.translation import gettext_lazy as _`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.mail.interfaces.forms.compose import WriteSessionMailForm; WriteSessionMailForm.clean(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: truy cập CSDL qua ORM/transaction (thay bằng stub): Prefetch | phương thức lớp cha qua super() (thay bằng stub): super().clean | phương thức/thuộc tính của self/cls (đối tượng giả): self._submissionless_placeholder_recipients, self._account_link_warning, self.filtered_submissions.select_related('track', 'submissi…, self.event.submissions.none, self.event.submissions.filter(code__in=added_submissions).s…, self.unreachable_recipients.append, … (+2)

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

### V2-006 `WriteSessionMailForm.clean`
`mail/interfaces/forms/compose.py:169-248` · phương thức · CC 13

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
