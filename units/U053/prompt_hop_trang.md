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
- Mã unit: `U053`
- Tên unit: `EventDashboardView.get_attention_items`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/dashboard.py`, dòng `205`–`297`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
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

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 8 (Tổng nhánh C2: 16; N = 18, E = 25, V(G) = 9)

START → 1
1   L206–208: event = self.request.event … if can_change_settings and not event.is_publ…   đúng → 2   sai → 3
2   L209: items.append({"type": "live"})   → 3
3   L210–215: blocker = ( … if blocker == "track":   đúng → 4   sai → 5
4   L216: items.append(   → 7
5   L226: elif blocker:   đúng → 6   sai → 7
6   L227: items.append(   → 7
7   L237: if self.reviews_missing:   đúng → 8   sai → 9
8   L238: items.append(   → 9
9   L250: if counts["pending"]:   đúng → 10   sai → 11
10  L251–256: states = "&".join( … items.append(   → 11
11  L268: if counts["accepted"]:   đúng → 12   sai → 13
12  L269: items.append(   → 13
13  L282: if self.request.user.has_perm("mail.list_queuedmail", event):   đúng → 14   sai → 16
14  L283–284: outbox_count = outbox_mails(event).count() … if outbox_count:   đúng → 15   sai → 16
15  L285: items.append(   → 16
16  L297: return items   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L208→L209 (Đúng)
  2. L208→L210 (Sai)
  3. L215→L216 (Đúng)
  4. L215→L226 (Sai)
  5. L226→L227 (Đúng)
  6. L226→L237 (Sai)
  7. L237→L238 (Đúng)
  8. L237→L250 (Sai)
  9. L250→L251 (Đúng)
  10. L250→L268 (Sai)
  11. L268→L269 (Đúng)
  12. L268→L282 (Sai)
  13. L282→L283 (Đúng)
  14. L282→L297 (Sai)
  15. L284→L285 (Đúng)
  16. L284→L297 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U053_EventDashboardView_get_attention_items.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.orga.views.dashboard`
- Chữ ký gọi: `def get_attention_items(self, can_change_settings, counts)`
- Phương thức của lớp `EventDashboardView`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Đối tượng HTTP request (có thể tạo bằng make_request)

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
| `U053-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U053_EventDashboardView_get_attention_items.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
