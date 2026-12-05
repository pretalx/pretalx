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
- Mã unit: `U026`
- Tên unit: `InfoStep.done`
- Loại: `phương thức`
- Vị trí: `src/pretalx/cfp/flow/steps.py`, dòng `218`–`287`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 218 |     def done(self, request, draft=False):
 219 |         self.request = request
 220 |         form = self.get_form(from_storage=True)
 221 |         form.is_valid()
 222 | 
 223 |         if access_code := getattr(request, "access_code", None):
 224 |             # Access code redemption is deferred to ``create_submission`` /
 225 |             # ``submit_draft`` so drafts do not consume codes.
 226 |             form.instance.access_code = access_code
 227 | 
 228 |         if form.instance._state.adding:
 229 |             # New proposal or new draft.
 230 |             form.instance.event = self.event
 231 |             form.instance.state = (
 232 |                 SubmissionStates.DRAFT if draft else SubmissionStates.SUBMITTED
 233 |             )
 234 |             form.save(commit=False)  # Apply default values
 235 |             submission = create_submission(
 236 |                 submission=form.instance,
 237 |                 user=request.user,
 238 |                 speakers=[request.user],
 239 |                 tags=form.cleaned_data.get("tags") or (),
 240 |                 invite_addresses=form.cleaned_data.get("additional_speaker"),
 241 |                 send_initial_mails=not draft,
 242 |             )
 243 |         else:
 244 |             submission = form.save()
 245 |             emails = form.cleaned_data.get("additional_speaker") or []
 246 |             if not draft and submission.state == SubmissionStates.DRAFT:
 247 |                 submit_draft(submission, user=request.user, invite_addresses=emails)
 248 |             else:
 249 |                 apply_invite_addresses(submission, emails, sender=request.user)
 250 | 
 251 |         if self._resources_enabled:
 252 |             formset = self.get_resource_formset(
 253 |                 submission=submission, from_storage=True
 254 |             )
 255 |             if formset and formset.is_valid():
 256 |                 for resource_form in formset.forms:
 257 |                     if resource_form.cleaned_data.get("DELETE"):
 258 |                         if resource_form.instance.pk:
 259 |                             resource_form.instance.delete()
 260 |                     elif resource_form.has_changed():
 261 |                         # Existing resources arrive bound to their pk via the
 262 |                         # hidden id field, so save() updates in place; new
 263 |                         # resources need the submission attached first.
 264 |                         resource = resource_form.save(commit=False)
 265 |                         resource.submission = submission
 266 |                         resource.save()
 267 | 
 268 |         message = _(
 269 |             "Congratulations, you’ve submitted your proposal! You can continue to make changes to it "
 270 |             "up to the submission deadline, and you will be notified of any changes or questions."
 271 |         )
 272 |         if request.user.email_verification_state == EmailVerificationState.UNVERIFIED:
 273 |             if draft:
 274 |                 message = _(
 275 |                     "Your draft has been saved. Confirm your email address to continue."
 276 |                 )
 277 |             else:
 278 |                 message = _(
 279 |                     "Congratulations, you’ve submitted your proposal! Confirm your email address to continue."
 280 |                 )
 281 |         elif draft:
 282 |             message = _(
 283 |                 "Your draft was saved. You can continue to edit it as long as the CfP is open."
 284 |             )
 285 |         messages.success(self.request, message)
 286 | 
 287 |         request.submission = submission
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 12 (Tổng nhánh C2: 24; N = 24, E = 35, V(G) = 13)

START → 1
1   L219–223: self.request = request … if access_code := getattr(request, "access_c…   đúng → 2   sai → 3
2   L226: form.instance.access_code = access_code   → 3
3   L228: if form.instance._state.adding:   đúng → 4   sai → 5
4   L230–235: form.instance.event = self.event … submission = create_submission(   → 8
5   L244–246: submission = form.save() … if not draft and submission.state == Submiss…   đúng → 6   sai → 7
6   L247: submit_draft(submission, user=request.user, invite_addresses=emails)   → 8
7   L249: apply_invite_addresses(submission, emails, sender=request.user)   → 8
8   L251: if self._resources_enabled:   sai → 16   đúng → 9
9   L252–255: formset = self.get_resource_formset( … if formset and formset.is_valid():   đúng → 10   sai → 16
10  L256: for resource_form in formset.forms:   lặp → 11   thoát vòng lặp → 16
11  L257: if resource_form.cleaned_data.get("DELETE"):   đúng → 12   sai → 14
12  L258: if resource_form.instance.pk:   sai → 10   đúng → 13
13  L259: resource_form.instance.delete()   → 10
14  L260: elif resource_form.has_changed():   sai → 10   đúng → 15
15  L264–266: resource = resource_form.save(commit=False) … resource.save()   → 10
16  L268–272: message = _( … if request.user.email_verification_state == …   đúng → 17   sai → 20
17  L273: if draft:   đúng → 18   sai → 19
18  L274: message = _(   → 22
19  L278: message = _(   → 22
20  L281: elif draft:   đúng → 21   sai → 22
21  L282: message = _(   → 22
22  L285–287: messages.success(self.request, message) … request.submission = submission   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L223→L226 (Đúng)
  2. L223→L228 (Sai)
  3. L228→L230 (Đúng)
  4. L228→L244 (Sai)
  5. L246→L247 (Đúng)
  6. L246→L249 (Sai)
  7. L251→L252 (Đúng)
  8. L251→L268 (Sai)
  9. L255→L256 (Đúng)
  10. L255→L268 (Sai)
  11. L256→L257 (lặp)
  12. L256→L268 (thoát vòng lặp)
  13. L257→L258 (Đúng)
  14. L257→L260 (Sai)
  15. L258→L256 (Sai)
  16. L258→L259 (Đúng)
  17. L260→L256 (Sai)
  18. L260→L264 (Đúng)
  19. L272→L273 (Đúng)
  20. L272→L281 (Sai)
  21. L273→L274 (Đúng)
  22. L273→L278 (Sai)
  23. L281→L282 (Đúng)
  24. L281→L285 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U026_InfoStep_done.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.cfp.flow.steps`
- Chữ ký gọi: `def done(self, request, draft=False)`
- Phương thức của lớp `InfoStep`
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
| `U026-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U026_InfoStep_done.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
