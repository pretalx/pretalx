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
- Mã unit: `V2-247`
- Tên unit: `Command.build_cfp_stage`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/management/commands/create_test_event.py`, dòng `168`–`229` · Độ phức tạp (CC): `2`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 168 |     def build_cfp_stage(self):
 169 |         """Targeting 53-85 total submissions, with at least some speakers with
 170 |         double submissions and some with multiple speakers.
 171 | 
 172 |         Submissions are distributed across the submission timeline in a
 173 |         realistic fashion.
 174 |         """
 175 |         target_talk_submissions = self.fake.random_int(min=40, max=65)
 176 |         target_workshop_submissions = self.fake.random_int(min=13, max=20)
 177 |         total_submissions = target_talk_submissions + target_workshop_submissions
 178 |         target_speaker_count = self.fake.random_int(
 179 |             min=int(total_submissions / 1.8), max=int(total_submissions / 1.1)
 180 |         )
 181 |         speakers = [self.build_speaker() for _ in range(target_speaker_count)]
 182 |         for _ in range(total_submissions - target_speaker_count):
 183 |             speakers.append(random.choice(speakers))  # noqa: S311  -- test data
 184 | 
 185 |         max_submission_time = min(now(), self.event.cfp.deadline)
 186 |         submission_times = [
 187 |             self.fake.date_time_between_dates(
 188 |                 datetime_start=max_submission_time - dt.timedelta(days=20),
 189 |                 datetime_end=max_submission_time - dt.timedelta(days=7),
 190 |             )
 191 |             for _ in range(int(total_submissions / 10))
 192 |         ]
 193 |         submission_times.extend(
 194 |             self.fake.date_time_between_dates(
 195 |                 datetime_start=max_submission_time - dt.timedelta(days=7),
 196 |                 datetime_end=max_submission_time - dt.timedelta(days=3),
 197 |             )
 198 |             for _ in range(int(total_submissions / 20))
 199 |         )
 200 |         submission_times.extend(
 201 |             self.fake.date_time_between_dates(
 202 |                 datetime_start=max_submission_time - dt.timedelta(days=3),
 203 |                 datetime_end=max_submission_time - dt.timedelta(days=1),
 204 |             )
 205 |             for _ in range(int(total_submissions / 20))
 206 |         )
 207 |         while len(submission_times) < total_submissions:
 208 |             submission_times.append(
 209 |                 self.fake.date_time_between_dates(
 210 |                     datetime_start=max_submission_time - dt.timedelta(days=1),
 211 |                     datetime_end=max_submission_time,
 212 |                 )
 213 |             )
 214 |         talk = self.event.submission_types.get(name__iexact="talk")
 215 |         workshop = self.event.submission_types.get(name__iexact="workshop")
 216 |         submission_types = [workshop for _ in range(target_workshop_submissions)] + [
 217 |             talk for _ in range(target_talk_submissions)
 218 |         ]
 219 |         random.shuffle(submission_types)
 220 |         submissions = [
 221 |             self.build_submission(speaker, submission_type, submission_time)
 222 |             for speaker, submission_type, submission_time in zip(
 223 |                 speakers, submission_types, submission_times, strict=False
 224 |             )
 225 |         ]
 226 |         for _ in range(self.fake.random_int(min=5, max=15)):
 227 |             submission = random.choice(submissions)  # noqa: S311  -- test data
 228 |             speaker = random.choice(speakers)  # noqa: S311  -- test data
 229 |             submission.speakers.add(speaker)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def build_cfp_stage(self)`
- Đường dẫn import: `pretalx.common.management.commands.create_test_event`
- Thuộc lớp: `Command(BaseCommand)`
- Thuộc tính `self` được đọc/gán: `self.build_speaker`, `self.build_submission`, `self.event`, `self.fake`
- Hàm/phương thức được gọi: `dt.timedelta`, `int`, `len`, `min`, `now`, `random.choice`, `random.shuffle`, `range`, `self.build_speaker`, `self.build_submission`, `self.event.submission_types.get`, `self.fake.date_time_between_dates`, `self.fake.random_int`, `speakers.append`, `submission.speakers.add`, `submission_times.append`, `submission_times.extend`, `zip`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.timezone import now`
  - `import datetime as dt`
  - `import random`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time)
- Driver gọi trực tiếp: `from pretalx.common.management.commands.create_test_event import Command; Command.build_cfp_stage(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `0` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: phương thức/thuộc tính của self/cls (đối tượng giả): self.fake.random_int, self.event.submission_types.get, self.build_speaker, self.fake.date_time_between_dates, self.build_submission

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

### V2-247 `Command.build_cfp_stage`
`common/management/commands/create_test_event.py:168-229` · phương thức · CC 2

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
