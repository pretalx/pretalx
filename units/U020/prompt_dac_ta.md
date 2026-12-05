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
- Mã unit: `U020`
- Tên unit: `draw_grid_for_day`
- Loại: `hàm`
- Vị trí: `src/pretalx/agenda/views/ascii.py`, dòng `185`–`234` · Độ phức tạp (CC): `19`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 185 | def draw_grid_for_day(day, col_width=20):
 186 |     talk_list = sorted(
 187 |         (talk for room in day["rooms"] for talk in room.get("talks", [])),
 188 |         key=lambda x: x.start,
 189 |     )
 190 |     if not talk_list:
 191 |         return None
 192 | 
 193 |     global_start = day.get("first_start", min(talk.start for talk in talk_list))
 194 |     global_end = day.get("last_end", max(talk.local_end for talk in talk_list))
 195 |     talks_by_room = {
 196 |         strip_control_characters(r["name"]): r["talks"] for r in day["rooms"]
 197 |     }
 198 |     cards_by_id = {talk.pk: talk_card(talk, col_width) for talk in talk_list}
 199 |     rooms = list(talks_by_room.keys())
 200 |     lines = ["        | " + " | ".join(f"{room:<{col_width - 2}}" for room in rooms)]
 201 |     tick_times = rrule.rrule(
 202 |         rrule.HOURLY, byminute=(0, 30), dtstart=global_start, until=global_end
 203 |     )
 204 | 
 205 |     for hour in rrule.rrule(
 206 |         rrule.HOURLY, byminute=range(0, 60, 5), dtstart=global_start, until=global_end
 207 |     ):
 208 |         starting_events = {
 209 |             room: next((e for e in talks_by_room[room] if e.start == hour), None)
 210 |             for room in rooms
 211 |         }
 212 |         running_events = {
 213 |             room: next(
 214 |                 (e for e in talks_by_room[room] if e.start < hour < e.local_end), None
 215 |             )
 216 |             for room in rooms
 217 |         }
 218 |         ending_events = {
 219 |             room: next((e for e in talks_by_room[room] if e.local_end == hour), None)
 220 |             for room in rooms
 221 |         }
 222 |         lines.append(
 223 |             draw_dt_line(
 224 |                 hour,
 225 |                 hour in tick_times,
 226 |                 starting_events,
 227 |                 running_events,
 228 |                 ending_events,
 229 |                 rooms,
 230 |                 col_width,
 231 |                 cards_by_id,
 232 |             )
 233 |         )
 234 |     return "\n".join(lines)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def draw_grid_for_day(day, col_width=20)`
- Đường dẫn import: `pretalx.agenda.views.ascii`
- Hàm/phương thức được gọi: `' | '.join`, `'\n'.join`, `day.get`, `draw_dt_line`, `lines.append`, `list`, `max`, `min`, `next`, `range`, `room.get`, `rrule.rrule`, `sorted`, `strip_control_characters`, `talk_card`, `talks_by_room.keys`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from dateutil import rrule`
  - `from pretalx.common.text.xml import strip_control_characters`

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

### U020 `draw_grid_for_day`
`agenda/views/ascii.py:185-234` · hàm · CC 19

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
