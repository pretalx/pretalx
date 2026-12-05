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
- Mã unit: `V2-004`
- Tên unit: `merge_speaker_profiles`
- Loại: `hàm`
- Vị trí: `src/pretalx/person/domain/profile.py`, dòng `172`–`244` · Độ phức tạp (CC): `15`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 171 | @transaction.atomic
 172 | def merge_speaker_profiles(merged, survivor, *, choices, user=None):
 173 |     log_data = {"merged_code": merged.code, "choices": dict(choices)}
 174 | 
 175 |     for field in MERGE_PROFILE_FIELDS:
 176 |         if choices.get(field) == "merged":
 177 |             setattr(survivor, field, getattr(merged, field))
 178 | 
 179 |     if merged.internal_notes:
 180 |         log_data["internal_notes_merged"] = True
 181 |         if survivor.internal_notes:
 182 |             survivor.internal_notes = (
 183 |                 f"{survivor.internal_notes}\n\n{merged.internal_notes}"
 184 |             )
 185 |         else:
 186 |             survivor.internal_notes = merged.internal_notes
 187 |     if merged.has_arrived and not survivor.has_arrived:
 188 |         survivor.has_arrived = True
 189 |         log_data["has_arrived_merged"] = True
 190 | 
 191 |     discarded_picture = merged.profile_picture
 192 |     if choices.get("picture") == "merged" and merged.profile_picture:
 193 |         discarded_picture = survivor.profile_picture
 194 |         survivor.profile_picture = merged.profile_picture
 195 |         merged.profile_picture = None
 196 |         merged.save(update_fields=["profile_picture"])
 197 |         adopt_profile_picture(survivor, survivor.user)
 198 |     if discarded_picture:
 199 |         # Bump the timestamp so the regular file cleanup picks it up.
 200 |         discarded_picture.save(update_fields=["updated"])
 201 | 
 202 |     if choices.get("availability") == "merged":
 203 |         survivor.availabilities.all().delete()
 204 |         merged.availabilities.update(person=survivor)
 205 |     else:
 206 |         merged.availabilities.all().delete()
 207 | 
 208 |     survivor_answers = {
 209 |         answer.question_id: answer
 210 |         for answer in survivor.answers.select_related("question", "speaker__event")
 211 |     }
 212 |     for answer in merged.answers.select_related("question", "speaker__event"):
 213 |         choice = choices.get(f"question_{answer.question_id}")
 214 |         existing = survivor_answers.get(answer.question_id)
 215 |         if choice == "merged" or (choice is None and existing is None):
 216 |             if existing:
 217 |                 existing.delete()
 218 |             answer.speaker = survivor
 219 |             answer.save(update_fields=["speaker"])
 220 |         else:
 221 |             answer.delete()
 222 | 
 223 |     survivor_submissions = set(
 224 |         SpeakerRole.objects.filter(speaker=survivor).values_list(
 225 |             "submission_id", flat=True
 226 |         )
 227 |     )
 228 |     for role in SpeakerRole.objects.filter(speaker=merged):
 229 |         if role.submission_id in survivor_submissions:
 230 |             role.delete()
 231 |         else:
 232 |             role.speaker = survivor
 233 |             role.save(update_fields=["speaker"])
 234 | 
 235 |     merged.feedback.update(speaker=survivor)
 236 | 
 237 |     for mail in merged.mails.all():
 238 |         mail.to_speakers.add(survivor)
 239 |         mail.to_speakers.remove(merged)
 240 | 
 241 |     merged.delete()
 242 |     survivor.save()
 243 |     survivor.log_action("pretalx.speaker.merge", person=user, data=log_data)
 244 |     return survivor
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def merge_speaker_profiles(merged, survivor, *, choices, user=None)`
- Đường dẫn import: `pretalx.person.domain.profile`
- Decorator: `transaction.atomic`
- Hàm/phương thức được gọi: `SpeakerRole.objects.filter`, `SpeakerRole.objects.filter(speaker=survivor).values_list`, `adopt_profile_picture`, `answer.delete`, `answer.save`, `choices.get`, `dict`, `discarded_picture.save`, `existing.delete`, `getattr`, `mail.to_speakers.add`, `mail.to_speakers.remove`, `merged.answers.select_related`, `merged.availabilities.all`, `merged.availabilities.all().delete`, `merged.availabilities.update`, `merged.delete`, `merged.feedback.update`, `merged.mails.all`, `merged.save`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db import transaction`
  - `from pretalx.submission.models import SpeakerRole`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.person.domain.profile import merge_speaker_profiles; merge_speaker_profiles(...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp/biến cùng module (thay bằng stub): adopt_profile_picture | truy cập CSDL qua ORM/transaction (thay bằng stub): SpeakerRole.objects.filter, SpeakerRole.objects.filter(speaker=survivor).values_list, @transaction.atomic | gọi trên tham số đầu vào (driver truyền đối tượng giả): merged.answers.select_related, merged.feedback.update, merged.mails.all, merged.delete, survivor.save, survivor.log_action, … (+8)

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

### V2-004 `merge_speaker_profiles`
`person/domain/profile.py:172-244` · hàm · CC 15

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
