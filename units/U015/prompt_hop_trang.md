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
- Mã unit: `U015`
- Tên unit: `nav_typeahead`
- Loại: `hàm`
- Vị trí: `src/pretalx/orga/views/typeahead.py`, dòng `84`–`224`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  83 | @scopes_disabled()
  84 | def nav_typeahead(request):
  85 |     organiser = request.GET.get("organiser")
  86 |     query = json.dumps(str(request.GET.get("query", "")))[1:-1]
  87 |     page = 1
  88 |     with suppress(ValueError):
  89 |         page = int(request.GET.get("page", "1"))
  90 | 
  91 |     qs_events = (
  92 |         request.user.get_events_with_any_permission()
  93 |         .filter(
  94 |             Q(name__icontains=query)
  95 |             | Q(slug__icontains=query)
  96 |             | Q(custom_domain__icontains=query)
  97 |             | Q(organiser__name__icontains=query)
  98 |             | Q(organiser__slug__icontains=query)
  99 |         )
 100 |         .select_related("organiser")
 101 |         .order_by("-date_from")
 102 |     )
 103 | 
 104 |     if not query:
 105 |         events = []
 106 |         for event in qs_events[:6]:
 107 |             serialized = serialize_event(event)
 108 |             serialized.pop("exact", None)
 109 |             events.append(serialized)
 110 |         return JsonResponse(
 111 |             {
 112 |                 "results": events[:5],
 113 |                 "has_more_events": len(events) > 5,
 114 |                 "pagination": {"more": False},
 115 |             }
 116 |         )
 117 | 
 118 |     show_user = (
 119 |         request.user.email and query.lower() in request.user.email.lower()
 120 |     ) or (request.user.name and query.lower() in request.user.name.lower())
 121 | 
 122 |     qs_orga = (
 123 |         Organiser.objects.filter(
 124 |             pk__in=request.user.teams.values_list("organiser", flat=True)
 125 |         )
 126 |         .annotate(n_events=Count("events"))
 127 |         .order_by("-n_events")
 128 |     )
 129 |     if organiser and show_user:
 130 |         qs_orga = qs_orga.filter(
 131 |             Q(name__icontains=query) | Q(slug__icontains=query) | Q(pk=organiser)
 132 |         )
 133 |     else:
 134 |         qs_orga = qs_orga.filter(Q(name__icontains=query) | Q(slug__icontains=query))
 135 | 
 136 |     if organiser:
 137 |         organiser = qs_orga.filter(pk=organiser).first()
 138 | 
 139 |     qs_submissions = Submission.objects.none()
 140 |     qs_speakers = SpeakerProfile.objects.none()
 141 |     if len(query) >= 3:
 142 |         # Submission search is restricted to events the user can change
 143 |         # submissions on. Reviewer events are intentionally excluded, since
 144 |         # track-limited reviewers must not see submissions outside their
 145 |         # tracks and the typeahead does not filter by track.
 146 |         submission_events = request.user.get_events_for_permission(
 147 |             can_change_submissions=True
 148 |         )
 149 |         if submission_events:
 150 |             qs_submissions = (
 151 |                 Submission.objects.filter(
 152 |                     Q(title__icontains=query) | Q(code__istartswith=query),
 153 |                     event__in=submission_events,
 154 |                 )
 155 |                 .select_related("event")
 156 |                 .order_by()
 157 |             )
 158 | 
 159 |         # Speaker search uses the same access logic as the organiser-level
 160 |         # speaker list, which includes reviewer events when the user has
 161 |         # explicit speakerprofile listing permission and skips track-limited
 162 |         # reviewer teams. The helper returns a subquery-only queryset; we let
 163 |         # it embed lazily into ``event__in`` rather than evaluating it here.
 164 |         qs_speakers = (
 165 |             SpeakerProfile.objects.filter(
 166 |                 Q(effective_name__icontains=query)
 167 |                 | Q(effective_email__iexact=query)
 168 |                 | Q(user__code__istartswith=query)
 169 |                 | Q(code__istartswith=query),
 170 |                 event__in=speaker_access_events_for_user(user=request.user),
 171 |             )
 172 |             .annotate(
 173 |                 has_submission=Exists(
 174 |                     Submission.objects.filter(
 175 |                         event=OuterRef("event"), speakers=OuterRef("pk")
 176 |                     )
 177 |                 )
 178 |             )
 179 |             .filter(has_submission=True)
 180 |             .select_related("event", "user")
 181 |             .order_by()
 182 |         )
 183 | 
 184 |     qs_users = User.objects.none()
 185 |     if request.user.is_administrator:
 186 |         qs_users = User.objects.filter(
 187 |             Q(name__icontains=query)
 188 |             | Q(email__icontains=query)
 189 |             | Q(code__istartswith=query)
 190 |         ).order_by("email")
 191 | 
 192 |     pagesize = 20
 193 |     offset = (page - 1) * pagesize
 194 |     results = (
 195 |         ([serialize_user(request.user)] if show_user else [])
 196 |         + [serialize_orga(e, query) for e in qs_orga[offset : offset + pagesize]]
 197 |         + [serialize_event(e, query) for e in qs_events[offset : offset + pagesize]]
 198 |         + [
 199 |             serialize_submission(e, query)
 200 |             for e in qs_submissions[offset : offset + pagesize]
 201 |         ]
 202 |         + [serialize_admin_user(e, query) for e in qs_users[offset : offset + pagesize]]
 203 |         + [serialize_speaker(e, query) for e in qs_speakers[offset : offset + pagesize]]
 204 |     )
 205 | 
 206 |     if show_user and organiser:
 207 |         current_organiser = serialize_orga(organiser, query)
 208 |         if current_organiser in results:
 209 |             results.remove(current_organiser)
 210 |         results.insert(1, current_organiser)
 211 | 
 212 |     results.sort(key=lambda result: not result.get("exact"))
 213 |     for result in results:
 214 |         result.pop("exact", None)
 215 | 
 216 |     total = (
 217 |         qs_orga.count()
 218 |         + qs_events.count()
 219 |         + qs_submissions.count()
 220 |         + qs_users.count()
 221 |         + qs_speakers.count()
 222 |     )
 223 |     doc = {"results": results, "pagination": {"more": total >= (offset + pagesize)}}
 224 |     return JsonResponse(doc)
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 10 (Tổng nhánh C2: 20; N = 26, E = 35, V(G) = 11)

START → 1
1   L85–104: organiser = request.GET.get("organiser") … if not query:   đúng → 2   sai → 6
2   L105: events = []   → 3
3   L106: for event in qs_events[:6]:   lặp → 4   thoát vòng lặp → 5
4   L107–109: serialized = serialize_event(event) … events.append(serialized)   → 3
5   L110: return JsonResponse(   → EXIT
6   L118–129: show_user = ( … if organiser and show_user:   đúng → 7   sai → 8
7   L130: qs_orga = qs_orga.filter(   → 9
8   L134: qs_orga = qs_orga.filter(Q(name__icontains=query) | Q(slug__icontains=query))   → 9
9   L136: if organiser:   đúng → 10   sai → 11
10  L137: organiser = qs_orga.filter(pk=organiser).first()   → 11
11  L139–141: qs_submissions = Submission.objects.none() … if len(query) >= 3:   đúng → 12   sai → 15
12  L146–149: submission_events = request.user.get_events_… … if submission_events:   đúng → 13   sai → 14
13  L150: qs_submissions = (   → 14
14  L164: qs_speakers = (   → 15
15  L184–185: qs_users = User.objects.none() … if request.user.is_administrator:   đúng → 16   sai → 17
16  L186: qs_users = User.objects.filter(   → 17
17  L192–206: pagesize = 20 … if show_user and organiser:   đúng → 18   sai → 21
18  L207–208: current_organiser = serialize_orga(organiser… … if current_organiser in results:   đúng → 19   sai → 20
19  L209: results.remove(current_organiser)   → 20
20  L210: results.insert(1, current_organiser)   → 21
21  L212: results.sort(key=lambda result: not result.get("exact"))   → 22
22  L213: for result in results:   lặp → 23   thoát vòng lặp → 24
23  L214: result.pop("exact", None)   → 22
24  L216–224: total = ( … return JsonResponse(doc)   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L104→L105 (Đúng)
  2. L104→L118 (Sai)
  3. L106→L107 (lặp)
  4. L106→L110 (thoát vòng lặp)
  5. L129→L130 (Đúng)
  6. L129→L134 (Sai)
  7. L136→L137 (Đúng)
  8. L136→L139 (Sai)
  9. L141→L146 (Đúng)
  10. L141→L184 (Sai)
  11. L149→L150 (Đúng)
  12. L149→L164 (Sai)
  13. L185→L186 (Đúng)
  14. L185→L192 (Sai)
  15. L206→L207 (Đúng)
  16. L206→L212 (Sai)
  17. L208→L209 (Đúng)
  18. L208→L210 (Sai)
  19. L213→L214 (lặp)
  20. L213→L216 (thoát vòng lặp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U015_nav_typeahead.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.orga.views.typeahead`
- Chữ ký gọi: `def nav_typeahead(request)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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
| `U015-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U015_nav_typeahead.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
