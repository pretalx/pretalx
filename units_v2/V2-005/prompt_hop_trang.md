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
- Mã unit: `V2-005`
- Tên unit: `activitylog_object_parts`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/log.py`, dòng `504`–`560`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 504 | def activitylog_object_parts(activitylog: ActivityLog):
 505 |     url = ""
 506 |     text = ""
 507 |     link_text = ""
 508 |     if isinstance(activitylog.content_object, Submission):
 509 |         url = activitylog.content_object.orga_urls.base
 510 |         link_text = escape(activitylog.content_object.title)
 511 |         text = _submission_label_text(activitylog.content_object)
 512 |     elif isinstance(activitylog.content_object, SubmissionComment):
 513 |         url = (
 514 |             activitylog.content_object.submission.orga_urls.comments
 515 |             + f"#comment-{activitylog.content_object.pk}"
 516 |         )
 517 |         link_text = escape(activitylog.content_object.submission.title)
 518 |         text = _submission_label_text(activitylog.content_object.submission)
 519 |     elif isinstance(activitylog.content_object, Review):
 520 |         url = activitylog.content_object.submission.orga_urls.reviews
 521 |         link_text = escape(activitylog.content_object.submission.title)
 522 |         text = _submission_label_text(activitylog.content_object.submission)
 523 |     elif isinstance(activitylog.content_object, Question):
 524 |         url = activitylog.content_object.urls.base
 525 |         link_text = escape(activitylog.content_object.question)
 526 |         text = _("Custom field")
 527 |     elif isinstance(activitylog.content_object, AnswerOption):
 528 |         url = activitylog.content_object.question.urls.base
 529 |         link_text = escape(activitylog.content_object.question.question)
 530 |         text = _("Custom field")
 531 |     elif isinstance(activitylog.content_object, Answer):
 532 |         if activitylog.content_object.submission:
 533 |             url = activitylog.content_object.submission.orga_urls.base
 534 |         else:
 535 |             url = activitylog.content_object.question.urls.base
 536 |         link_text = escape(activitylog.content_object.question.question)
 537 |         text = _("Response to custom field")
 538 |     elif isinstance(activitylog.content_object, CfP):
 539 |         url = activitylog.content_object.urls.text
 540 |         link_text = _("Call for Proposals")
 541 |     elif isinstance(activitylog.content_object, MailTemplate):
 542 |         url = activitylog.content_object.urls.base
 543 |         text = _("Email template")
 544 |         link_text = escape(activitylog.content_object.subject)
 545 |     elif isinstance(activitylog.content_object, QueuedMail):
 546 |         url = activitylog.content_object.urls.base
 547 |         text = _("Email")
 548 |         link_text = escape(activitylog.content_object.subject)
 549 |     elif isinstance(activitylog.content_object, SpeakerProfile):
 550 |         url = activitylog.content_object.orga_urls.base
 551 |         text = _("Speaker")
 552 |         link_text = escape(activitylog.content_object.get_display_name())
 553 |     elif isinstance(activitylog.content_object, Event):
 554 |         url = activitylog.content_object.orga_urls.base
 555 |         text = _("Event")
 556 |         link_text = escape(activitylog.content_object.name)
 557 |     elif url := generic_object_url(activitylog.content_object):
 558 |         link_text = escape(str(activitylog.content_object))
 559 |     link_text = link_text or url
 560 |     return text, url, link_text
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 13 (Tổng nhánh C2: 26; N = 30, E = 42, V(G) = 14)

START → 1
1   L505–508: url = "" … if isinstance(activitylog.content_object, Su…   đúng → 2   sai → 3
2   L509–511: url = activitylog.content_object.orga_urls.b… … text = _submission_label_text(activitylog.co…   → 28
3   L512: elif isinstance(activitylog.content_object, SubmissionComment):   đúng → 4   sai → 5
4   L513–518: url = ( … text = _submission_label_text(activitylog.co…   → 28
5   L519: elif isinstance(activitylog.content_object, Review):   đúng → 6   sai → 7
6   L520–522: url = activitylog.content_object.submission.… … text = _submission_label_text(activitylog.co…   → 28
7   L523: elif isinstance(activitylog.content_object, Question):   đúng → 8   sai → 9
8   L524–526: url = activitylog.content_object.urls.base … text = _("Custom field")   → 28
9   L527: elif isinstance(activitylog.content_object, AnswerOption):   đúng → 10   sai → 11
10  L528–530: url = activitylog.content_object.question.ur… … text = _("Custom field")   → 28
11  L531: elif isinstance(activitylog.content_object, Answer):   đúng → 12   sai → 16
12  L532: if activitylog.content_object.submission:   đúng → 13   sai → 14
13  L533: url = activitylog.content_object.submission.orga_urls.base   → 15
14  L535: url = activitylog.content_object.question.urls.base   → 15
15  L536–537: link_text = escape(activitylog.content_objec… … text = _("Response to custom field")   → 28
16  L538: elif isinstance(activitylog.content_object, CfP):   đúng → 17   sai → 18
17  L539–540: url = activitylog.content_object.urls.text … link_text = _("Call for Proposals")   → 28
18  L541: elif isinstance(activitylog.content_object, MailTemplate):   đúng → 19   sai → 20
19  L542–544: url = activitylog.content_object.urls.base … link_text = escape(activitylog.content_objec…   → 28
20  L545: elif isinstance(activitylog.content_object, QueuedMail):   đúng → 21   sai → 22
21  L546–548: url = activitylog.content_object.urls.base … link_text = escape(activitylog.content_objec…   → 28
22  L549: elif isinstance(activitylog.content_object, SpeakerProfile):   đúng → 23   sai → 24
23  L550–552: url = activitylog.content_object.orga_urls.b… … link_text = escape(activitylog.content_objec…   → 28
24  L553: elif isinstance(activitylog.content_object, Event):   đúng → 25   sai → 26
25  L554–556: url = activitylog.content_object.orga_urls.b… … link_text = escape(activitylog.content_objec…   → 28
26  L557: elif url := generic_object_url(activitylog.content_object):   đúng → 27   sai → 28
27  L558: link_text = escape(str(activitylog.content_object))   → 28
28  L559–560: link_text = link_text or url … return text, url, link_text   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L508→L509 (Đúng)
  2. L508→L512 (Sai)
  3. L512→L513 (Đúng)
  4. L512→L519 (Sai)
  5. L519→L520 (Đúng)
  6. L519→L523 (Sai)
  7. L523→L524 (Đúng)
  8. L523→L527 (Sai)
  9. L527→L528 (Đúng)
  10. L527→L531 (Sai)
  11. L531→L532 (Đúng)
  12. L531→L538 (Sai)
  13. L532→L533 (Đúng)
  14. L532→L535 (Sai)
  15. L538→L539 (Đúng)
  16. L538→L541 (Sai)
  17. L541→L542 (Đúng)
  18. L541→L545 (Sai)
  19. L545→L546 (Đúng)
  20. L545→L549 (Sai)
  21. L549→L550 (Đúng)
  22. L549→L553 (Sai)
  23. L553→L554 (Đúng)
  24. L553→L557 (Sai)
  25. L557→L558 (Đúng)
  26. L557→L559 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_005_activitylog_object_parts.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.log`
- Chữ ký gọi: `def activitylog_object_parts(activitylog: ActivityLog)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation)
- Driver gọi trực tiếp: `from pretalx.common.log import activitylog_object_parts; activitylog_object_parts(...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp/biến cùng module (thay bằng stub): _submission_label_text, generic_object_url | gọi trên tham số đầu vào (driver truyền đối tượng giả): activitylog.content_object.get_display_name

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
| `V2-005-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_005_activitylog_object_parts.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
