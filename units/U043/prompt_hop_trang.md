# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy thiết kế bộ test cho **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 theo phương pháp **kiểm thử luồng điều khiển (CFT)**, sao cho đạt **100% độ phủ nhánh C2**, rồi viết bộ test đó thành **mã nguồn `pytest`** chạy được trong thư mục `kiemthu_tests/Unit/bo_test_c2/`.

- Dự án: **pretalx** (viết bằng Python 3.13 và Django).
- Bộ test cần **kiểm tra đúng kết quả thực tế** của hàm (dùng câu lệnh `assert` hoặc `pytest.raises(...)`), không chỉ gọi hàm cho chạy qua dòng lệnh.

---

# 2. KHÁI NIỆM

- **CFG (đồ thị luồng điều khiển)**: sơ đồ các bước chạy của hàm.
  - Mỗi **node** (đánh số `1, 2, 3, ...`) là một đoạn lệnh chạy liền nhau hoặc một chỗ rẽ nhánh; mũi tên `→` nối các node theo thứ tự thực thi từ `START` tới `EXIT`.
- **Điểm rẽ nhánh**: câu lệnh nơi chương trình chọn hướng đi theo một điều kiện: `if`, `elif`, vòng lặp `for` / `while`, `match/case`.
  - Mỗi `if` / `elif` / `while` có **2 nhánh**: điều kiện `Đúng` (đi vào thân lệnh) và điều kiện `Sai` (bỏ qua thân lệnh).
  - Mỗi vòng `for` có **2 nhánh**: `lặp` (vào thân vòng lặp) và `thoát vòng lặp` (hết phần tử để lặp).
  - Mỗi `match/case` có **2 nhánh**: `khớp` và `không khớp`.
  - Điều kiện ghép trên cùng dòng `if` như `a and b`, `a or b` được công cụ đo phủ tính là **một** điểm rẽ nhánh (gồm nhánh `Đúng` và nhánh `Sai` của cả câu lệnh `if`).
- **Độ phức tạp vòng `V(G)`**:
  - `V(G) = E − N + 2P`, với `N` là tổng số khối trong đồ thị (tính cả `START` và `EXIT`), `E` là tổng số mũi tên nối, `P` là số phần tách rời (thường bằng `1`).
  - Khi đồ thị liền mạch: `V(G) = số điểm rẽ nhánh + 1`.
- **Độ phủ C2 (phủ nhánh)**: mọi nhánh của mọi điểm rẽ nhánh mà công cụ `coverage.py` đo được đều phải được chạy qua ít nhất 1 lần.
  - `C2 = số nhánh đã chạy qua / tổng số nhánh đo được × 100%`.
  - C2 chặt hơn C1 (chỉ yêu cầu mỗi câu lệnh chạy ít nhất 1 lần). Ví dụ `if x > 0: y = 1`: chỉ cần `x > 0` là đạt 100% C1, nhưng C2 cần thêm 1 test với `x <= 0` để đi qua nhánh `Sai`.
- **Test path (đường kiểm thử)**: một đường đi hoàn chỉnh trên CFG từ `START` tới `EXIT`, ghi rõ ở mỗi điểm rẽ nhánh đi theo nhánh nào (ví dụ: `node 1 (L365): Đúng → L371`).
- **Nhánh không thể đi tới**: nhánh mà không có dữ liệu đầu vào nào làm chương trình đi vào được (ví dụ hai điều kiện mâu thuẫn nhau). Nếu gặp phải ghi rõ lý do.
- **Quy tắc kiểm thử vòng lặp**:
  - **Vòng lặp có giới hạn số lần lặp `n`** (ví dụ `for` duyệt danh sách hoặc khoảng có cận trên `n`): kiểm thử với **0, 1, 2, một số ở giữa, `n - 1`, `n`** lần lặp (thêm `n + 1` nếu đầu vào cho phép vượt cận).
  - **Vòng lặp không có giới hạn cố định** (`while` lặp tới khi thỏa điều kiện): kiểm thử **0, 1, 2** lần lặp và **mỗi cách thoát vòng lặp** (`break`, `return`, điều kiện sai) ít nhất 1 lần.
  - Số lần lặp nào không thực hiện được phải ghi rõ lý do.
- **Quy định định dạng kiểu dữ liệu khi chọn giá trị đầu vào**:
  - `int`: số nguyên chuẩn, bước nhảy `±1`.
  - `float` / `Decimal`: trình bày **2 chữ số sau dấu phẩy**, bước nhảy cận ngưỡng `±0.01` (ví dụ `2.24`, `2.25`, `2.26`).
  - `str` / `list` / `set` / `dict`: kích thước nhỏ gọn (tối đa 5 phần tử trừ khi điều kiện đường đi bắt buộc lớn hơn), bước nhảy `±1` ký tự/phần tử.
  - `date`: `YYYY-MM-DD`, bước nhảy `±1 ngày`; `datetime`: `YYYY-MM-DD HH:MM:SS` (UTC, cố định bằng `@freeze_time`), bước nhảy `±1 giây`.
  - Chỉ chọn dữ liệu trên **các biến truyền vào / thuộc tính đầu vào**, không tự sửa trực tiếp biến cục bộ bên trong hàm.
- **Trường hợp `C2 = N/A` (hàm có quyết định nằm gọn trong một biểu thức)**:
  - Trong Python, các quyết định viết gọn trong một biểu thức (`a and b`, `a or b`, `x if c else y`, hoặc `for`/`if` trong biểu thức tạo danh sách/từ điển) không tạo mũi tên rẽ nhánh giữa hai dòng lệnh nên `coverage.py` báo `0 nhánh (C2 = N/A)`.
  - Với trường hợp này, mục 3.2 sẽ cung cấp **danh sách điều kiện con** để bạn thiết kế test sao cho mỗi điều kiện con đều nhận đủ hai kết quả (`Đúng`/`Sai` hoặc `lặp`/`thoát`).

---

# 3. ĐẦU VÀO

## 3.1. Unit cần test
- Mã unit: `U043`
- Tên unit: `FrabJsonExporter._get_data`
- Loại: `phương thức`
- Vị trí: `src/pretalx/schedule/interfaces/exporters.py`, dòng `199`–`313`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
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

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 0 (Tổng nhánh C2: 0; N = 3, E = 2, V(G) = 1)
Ghi chú: coverage.py không ghi nhận nhánh giữa các dòng (C2 = N/A); xem danh sách điều kiện con bên dưới.

START → 1
1   L200–201: schedule = self.schedule … return {   → EXIT
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `str(room.description)` (L219) | toán hạng or | Đúng: U043-WB-02, U043-WB-01 | Sai: U043-WB-01 |
| 2 | `for room in self.export_rooms` (L222) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 3 | `for track in self.event.tracks.all()` (L226) | vòng lặp for | lặp: U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 4 | `talk.submission.image` (L242) | biểu thức ba ngôi | Đúng: U043-WB-01 | Sai: U043-WB-02, U043-WB-01 |
| 5 | `talk.submission.track` (L256) | biểu thức ba ngôi | Đúng: U043-WB-01 | Sai: U043-WB-02, U043-WB-01 |
| 6 | `person.profile_picture_id` (L273) | biểu thức ba ngôi | Đúng: U043-WB-02, U043-WB-01 | Sai: U043-WB-01 |
| 7 | `self.event.cfp.request_avatar` (L274) | biểu thức ba ngôi | Đúng: U043-WB-01 | Sai: U043-WB-02 |
| 8 | `for person in talk.submission.sorted_speakers` (L282) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 9 | `for resource in talk.submission.public_resources` (L290) | vòng lặp for | lặp: U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 10 | `resource.link` (L291) | lọc comprehension | Đúng: U043-WB-01 | Sai: U043-WB-01 |
| 11 | `for resource in talk.submission.public_resources` (L301) | vòng lặp for | lặp: U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 12 | `resource.link` (L302) | lọc comprehension | Đúng: U043-WB-01 | Sai: U043-WB-01 |
| 13 | `for talk in room["talks"]` (L305) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 14 | `for room in day["rooms"]` (L307) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |
| 15 | `for day in self.data` (L310) | vòng lặp for | lặp: U043-WB-02, U043-WB-01 | thoát: U043-WB-02, U043-WB-01 |

## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U043_FrabJsonExporter__get_data.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.schedule.interfaces.exporters`
- Chữ ký gọi: `def _get_data(self, **kwargs)`
- Phương thức của lớp `FrabJsonExporter`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Thời gian hiện tại (cố định bằng @freeze_time); Đối tượng HTTP request (có thể tạo bằng make_request)

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST

1. **Phủ 100% nhánh C2**: mọi nhánh (đúng và sai / lặp và thoát) trong CFG ở mục 3.2 đều phải có ít nhất 1 test đi qua (nếu `C2 = N/A`, phủ hết các kết quả của từng điều kiện con).
2. **Dùng ít test nhất có thể**: một test nên đi qua nhiều nhánh chưa được phủ; có thể gom các trường hợp cùng cấu trúc bằng `@pytest.mark.parametrize`.
3. **Mỗi test ứng với một test path**: ghi rõ đường đi qua các node và các nhánh mà test đó phủ.
4. **Dữ liệu đầu vào rõ ràng, đúng định dạng kiểu dữ liệu và tái lập được**:
   - Tuân thủ quy định định dạng ở mục 2 (`int` bước `±1`, `float` 2 chữ số sau dấu phẩy bước `±0.01`, `date` `±1 ngày`, `datetime` `±1 giây`, tập hợp nhỏ gọn).
   - Nếu dùng thời gian hiện tại, cố định bằng `@freeze_time(...)` hoặc dùng độ lệch ngày cố định (`timedelta`).
   - Không phụ thuộc mạng, không đọc file ngoài dự kiến; nếu dùng số ngẫu nhiên phải đặt seed cố định.
5. **Kiểm tra kết quả trả về / ngoại lệ**: mỗi test phải có câu lệnh kiểm tra `assert` hoặc `pytest.raises(...)`.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc mã nguồn (mục 3.1) và CFG / bảng điều kiện (mục 3.2).
2. Liệt kê tất cả các nhánh cần phủ (hoặc các điều kiện con nếu `C2 = N/A`).
3. Chọn các test path từ `START` tới `EXIT` sao cho phủ hết mọi nhánh có thể đi tới.
4. Với mỗi test path: xác định điều kiện đường đi → chọn bộ `Input` cụ thể thỏa điều kiện đó → xác định `Expected Output (EO)`.
5. Viết code `pytest` hoàn chỉnh, kiểm tra lại từng nhánh ở mục 3.2 xem đã có test phủ hết chưa.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

**A. Test paths**

| Path | Đường đi (theo số node) | Các nhánh C2 / điều kiện đi qua |
|---|---|---|
| `P1` | `START → 1 → 2 → ... → EXIT` | `node 1 (L...): Đúng; ...` |

**B. Bộ test case**

| Test Case ID | Path | Input | Expected Output (EO) (`assert`) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| `U043-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U043_FrabJsonExporter__get_data.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
