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
- Mã unit: `U009`
- Tên unit: `SubmitWizard.dispatch`
- Loại: `phương thức`
- Vị trí: `src/pretalx/cfp/views/wizard.py`, dòng `51`–`112`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  50 |     @transaction.atomic
  51 |     def dispatch(self, request, *args, **kwargs):
  52 |         self.event = self.request.event
  53 |         request.access_code = None
  54 |         if access_code := request.GET.get("access_code"):
  55 |             access_code = request.event.submitter_access_codes.filter(
  56 |                 code__iexact=access_code
  57 |             ).first()
  58 |             if access_code and access_code.is_valid:
  59 |                 request.access_code = access_code
  60 |         if (
  61 |             not request.access_code
  62 |             and not request.event.cfp.is_open_without_access_code
  63 |         ):
  64 |             messages.error(request, _("Proposals are closed"))
  65 |             return redirect(
  66 |                 reverse("cfp:event.start", kwargs={"event": request.event.slug})
  67 |             )
  68 |         if limit_message := submission_limit_message(request.event, request.user):
  69 |             messages.error(request, limit_message)
  70 |             return redirect(request.event.urls.user_submissions)
  71 |         step = None
  72 |         for step in request.event.cfp_flow.steps:
  73 |             if not step.is_applicable(request):
  74 |                 continue
  75 |             if step.identifier == kwargs["step"]:
  76 |                 break
  77 |             step.is_before = True
  78 |             step.resolved_url = step.get_step_url(request)
  79 |         if getattr(step, "is_before", False):  # The current step URL is incorrect
  80 |             raise Http404
  81 |         handler = getattr(step, request.method.lower(), self.http_method_not_allowed)
  82 |         result = handler(request)
  83 | 
  84 |         if request.method == "POST" and (
  85 |             request.POST.get("action", "submit") == "draft"
  86 |             or (step.identifier == "user" and request.GET.get("draft") == "1")
  87 |         ):
  88 |             # Check if the current step is valid before saving as draft
  89 |             # If the form is invalid, the handler already displayed errors and returned
  90 |             # the form page, so we should return that result instead of trying to save
  91 |             step.request = request
  92 |             if not step.is_completed(request):
  93 |                 # Form is invalid, return the error page that was already rendered by the handler
  94 |                 return result
  95 |             return self.done(
  96 |                 request,
  97 |                 draft=True,
  98 |                 steps=[
  99 |                     step
 100 |                     for step in request.event.cfp_flow.steps
 101 |                     if getattr(step, "is_before", False)
 102 |                     or step.identifier == kwargs["step"]
 103 |                     or step.identifier == "user"
 104 |                 ],
 105 |             )
 106 |         if request.method == "GET" or (
 107 |             step.get_next_applicable(request) or not step.is_completed(request)
 108 |         ):
 109 |             if result and (csp_change := step.get_csp_update(request)):
 110 |                 result._csp_update = csp_change  # noqa: SLF001 -- django-csp convention
 111 |             return result
 112 |         return self.done(request)
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 11 (Tổng nhánh C2: 22; N = 25, E = 35, V(G) = 12)

START → 1
1   L52–54: self.event = self.request.event … if access_code := request.GET.get("access_co…   đúng → 2   sai → 4
2   L55–58: access_code = request.event.submitter_access… … if access_code and access_code.is_valid:   đúng → 3   sai → 4
3   L59: request.access_code = access_code   → 4
4   L60: if (   đúng → 5   sai → 6
5   L64–65: messages.error(request, _("Proposals are clo… … return redirect(   → EXIT
6   L68: if limit_message := submission_limit_message(request.event, request.user):   đúng → 7   sai → 8
7   L69–70: messages.error(request, limit_message) … return redirect(request.event.urls.user_subm…   → EXIT
8   L71: step = None   → 9
9   L72: for step in request.event.cfp_flow.steps:   lặp → 10   thoát vòng lặp → 15
10  L73: if not step.is_applicable(request):   đúng → 11   sai → 12
11  L74: continue   → 9
12  L75: if step.identifier == kwargs["step"]:   đúng → 13   sai → 14
13  L76: break   → 15
14  L77–78: step.is_before = True … step.resolved_url = step.get_step_url(reques…   → 9
15  L79: if getattr(step, "is_before", False): # The current step URL is incorrect   đúng → 16   sai → 17
16  L80: raise Http404   → EXIT
17  L81–84: handler = getattr(step, request.method.lower… … if request.method == "POST" and (   đúng → 18   sai → 21
18  L91–92: step.request = request … if not step.is_completed(request):   đúng → 19   sai → 20
19  L94: return result   → EXIT
20  L95: return self.done(   → EXIT
21  L106: if request.method == "GET" or (   đúng → 22   sai → 23
22  L109–111: if result and (csp_change := step.get_csp_up… … return result   → EXIT
23  L112: return self.done(request)   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L54→L55 (Đúng)
  2. L54→L60 (Sai)
  3. L58→L59 (Đúng)
  4. L58→L60 (Sai)
  5. L60→L64 (Đúng)
  6. L60→L68 (Sai)
  7. L68→L69 (Đúng)
  8. L68→L71 (Sai)
  9. L72→L73 (lặp)
  10. L72→L79 (thoát vòng lặp)
  11. L73→L74 (Đúng)
  12. L73→L75 (Sai)
  13. L75→L76 (Đúng)
  14. L75→L77 (Sai)
  15. L79→L80 (Đúng)
  16. L79→L81 (Sai)
  17. L84→L106 (Sai)
  18. L84→L91 (Đúng)
  19. L92→L94 (Đúng)
  20. L92→L95 (Sai)
  21. L106→L109 (Đúng)
  22. L106→L112 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.cfp.views.wizard`
- Chữ ký gọi: `def dispatch(self, request, *args, **kwargs)`
- Phương thức của lớp `SubmitWizard`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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
| `U009-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U009_SubmitWizard_dispatch.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
