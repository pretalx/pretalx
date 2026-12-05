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
- Mã unit: `U056`
- Tên unit: `calculate_schedule_changes`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/changes.py`, dòng `166`–`243` · Độ phức tạp (CC): `14`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 166 | def calculate_schedule_changes(schedule) -> dict:
 167 |     result = {
 168 |         "count": 0,
 169 |         "action": "update",
 170 |         "new_talks": [],
 171 |         "canceled_talks": [],
 172 |         "moved_talks": [],
 173 |     }
 174 | 
 175 |     if not schedule.previous_schedule:
 176 |         result["action"] = "create"
 177 |         return result
 178 | 
 179 |     class Slot(NamedTuple):
 180 |         submission: object
 181 |         room: object
 182 |         local_start: object
 183 | 
 184 |     old_slots = {
 185 |         Slot(slot.submission, slot.room, slot.local_start): slot
 186 |         for slot in schedule.previous_schedule.scheduled_talks
 187 |     }
 188 |     new_slots = {
 189 |         Slot(slot.submission, slot.room, slot.local_start): slot
 190 |         for slot in schedule.scheduled_talks
 191 |     }
 192 | 
 193 |     old_slot_set = set(old_slots.keys())
 194 |     new_slot_set = set(new_slots.keys())
 195 |     old_submissions = {slot.submission for slot in old_slots}
 196 |     new_submissions = {slot.submission for slot in new_slots}
 197 |     handled_submissions = set()
 198 |     new_by_submission = defaultdict(list)
 199 |     old_by_submission = defaultdict(list)
 200 | 
 201 |     for slot in new_slot_set:
 202 |         new_by_submission[slot.submission].append(new_slots[slot])
 203 |     for slot in old_slot_set:
 204 |         old_by_submission[slot.submission].append(old_slots[slot])
 205 | 
 206 |     moved_or_missing = old_slot_set - new_slot_set - {None}
 207 |     moved_or_new = new_slot_set - old_slot_set - {None}
 208 | 
 209 |     for entry in moved_or_missing:
 210 |         if entry.submission in handled_submissions:
 211 |             continue
 212 |         if entry.submission not in new_submissions:
 213 |             result["canceled_talks"] += old_by_submission[entry.submission]
 214 |         else:
 215 |             new, canceled, moved = _handle_submission_move(
 216 |                 entry.submission, old_slots, new_slots
 217 |             )
 218 |             result["new_talks"] += new
 219 |             result["canceled_talks"] += canceled
 220 |             result["moved_talks"] += moved
 221 |         handled_submissions.add(entry.submission)
 222 | 
 223 |     for entry in moved_or_new:
 224 |         if entry.submission in handled_submissions:
 225 |             continue
 226 |         if entry.submission not in old_submissions:
 227 |             result["new_talks"] += new_by_submission[entry.submission]
 228 |         else:
 229 |             new, canceled, moved = _handle_submission_move(
 230 |                 entry.submission, old_slots, new_slots
 231 |             )
 232 |             result["new_talks"] += new
 233 |             result["canceled_talks"] += canceled
 234 |             result["moved_talks"] += moved
 235 |         handled_submissions.add(entry.submission)
 236 | 
 237 |     result["count"] = (
 238 |         len(result["new_talks"])
 239 |         + len(result["canceled_talks"])
 240 |         + len(result["moved_talks"])
 241 |     )
 242 | 
 243 |     return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def calculate_schedule_changes(schedule) -> dict`
- Đường dẫn import: `pretalx.schedule.domain.changes`
- Hàm/phương thức được gọi: `Slot`, `_handle_submission_move`, `defaultdict`, `handled_submissions.add`, `len`, `new_by_submission[slot.submission].append`, `new_slots.keys`, `old_by_submission[slot.submission].append`, `old_slots.keys`, `set`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from collections import defaultdict`
  - `from typing import NamedTuple`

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

### U056 `calculate_schedule_changes`
`schedule/domain/changes.py:166-243` · hàm · CC 14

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
