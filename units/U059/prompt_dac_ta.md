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
- Mã unit: `U059`
- Tên unit: `draw_dt_line`
- Loại: `hàm`
- Vị trí: `src/pretalx/agenda/views/ascii.py`, dòng `127`–`182` · Độ phức tạp (CC): `13`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 127 | def draw_dt_line(
 128 |     dt,
 129 |     is_tick,
 130 |     starting_events,
 131 |     running_events,
 132 |     ending_events,
 133 |     rooms,
 134 |     col_width,
 135 |     cards_by_id,
 136 | ):
 137 |     line_parts = [f"{dt:%H:%M} --" if is_tick else " " * 8]
 138 |     fill_char = "-" if is_tick else " "
 139 | 
 140 |     room = rooms[0]
 141 |     start, run, end = (starting_events[room], running_events[room], ending_events[room])
 142 | 
 143 |     if start or end:
 144 |         line_parts.append(
 145 |             get_separator(bool(end), bool(start), False, False) + LR * col_width
 146 |         )
 147 |     elif run:
 148 |         line_parts.append(UD + next(cards_by_id[run.pk]))
 149 |     else:
 150 |         line_parts.append(fill_char * (col_width + 1))
 151 | 
 152 |     for loc1, loc2 in pairwise(rooms):
 153 |         start1, run1, end1 = (
 154 |             starting_events[loc1],
 155 |             running_events[loc1],
 156 |             ending_events[loc1],
 157 |         )
 158 |         start2, run2, end2 = (
 159 |             starting_events[loc2],
 160 |             running_events[loc2],
 161 |             ending_events[loc2],
 162 |         )
 163 |         line_parts += get_line_parts(
 164 |             start1, start2, end1, end2, run1, run2, fill_char=fill_char
 165 |         )
 166 |         if run2:
 167 |             line_parts.append(next(cards_by_id[run2.pk]))
 168 |         elif start2 or end2:
 169 |             line_parts.append(LR * col_width)
 170 |         else:
 171 |             line_parts.append(fill_char * col_width)
 172 | 
 173 |     room = rooms[-1]
 174 |     start, run, end = (starting_events[room], running_events[room], ending_events[room])
 175 | 
 176 |     if start or end:
 177 |         line_parts.append(get_separator(False, False, bool(start), bool(end)))
 178 |     elif run:
 179 |         line_parts.append(UD)
 180 |     else:
 181 |         line_parts.append(fill_char)
 182 |     return "".join(line_parts)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def draw_dt_line(dt, is_tick, starting_events, running_events, ending_events, rooms, col_width, cards_by_id)`
- Đường dẫn import: `pretalx.agenda.views.ascii`
- Hàm/phương thức được gọi: `''.join`, `bool`, `get_line_parts`, `get_separator`, `line_parts.append`, `next`, `pairwise`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from itertools import pairwise`
  - `from pretalx.common.text.console import LR`
  - `from pretalx.common.text.console import UD`
  - `from pretalx.common.text.console import get_separator`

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

### U059 `draw_dt_line`
`agenda/views/ascii.py:127-182` · hàm · CC 13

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
