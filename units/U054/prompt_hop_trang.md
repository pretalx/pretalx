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
- Mã unit: `U054`
- Tên unit: `UserSettings.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/person.py`, dòng `81`–`128`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  80 |     @transaction.atomic
  81 |     def post(self, request, *args, **kwargs):
  82 |         if request.POST.get("form") == "cancel_email_change":
  83 |             cancel_email_change(request.user)
  84 |             messages.success(request, phrases.base.email_change_cancelled)
  85 |         elif self.login_form.is_bound and self.login_form.is_valid():
  86 |             self.login_form.save()
  87 |             messages.success(request, phrases.base.saved)
  88 |             if self.login_form.email_change_requested:
  89 |                 messages.info(
  90 |                     request,
  91 |                     phrases.base.email_confirmation_sent
  92 |                     % {"email": self.login_form.cleaned_data["email"]},
  93 |                 )
  94 |         elif self.profile_form.is_bound and self.profile_form.is_valid():
  95 |             self.profile_form.save()
  96 |             messages.success(request, phrases.base.saved)
  97 |             request.user.log_action("pretalx.user.profile.update")
  98 |         elif (
  99 |             self.token_form.is_bound
 100 |             and is_any_organiser(request.user, None)
 101 |             and self.token_form.is_valid()
 102 |         ):
 103 |             token = self.token_form.save()
 104 |             messages.info(
 105 |                 request,
 106 |                 _(
 107 |                     "This is your new API token. Please make sure to save it, as it will not be shown again:"
 108 |                 )
 109 |                 + f" {token.token}",
 110 |             )
 111 |             token.log_action(
 112 |                 "pretalx.user.token.create", person=request.user, data=token.serialize()
 113 |             )
 114 |         elif token_id := request.POST.get("tokenupgrade"):
 115 |             token = request.user.api_tokens.filter(pk=token_id).first()
 116 |             if token:
 117 |                 upgrade_token(token)
 118 |                 messages.success(request, _("The API token has been upgraded."))
 119 |         elif token_id := request.POST.get("revoke"):
 120 |             with scopes_disabled():
 121 |                 token = request.user.api_tokens.filter(pk=token_id).first()
 122 |             if token:
 123 |                 revoke_token(token)
 124 |                 messages.success(request, _("The API token was revoked."))
 125 |         else:
 126 |             messages.error(self.request, phrases.base.error_saving_changes)
 127 |             return self.get(request, *args, **kwargs)
 128 |         return redirect(self.get_success_url())
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 19, E = 27, V(G) = 10)

START → 1
1   L82: if request.POST.get("form") == "cancel_email_change":   đúng → 2   sai → 3
2   L83–84: cancel_email_change(request.user) … messages.success(request, phrases.base.email…   → 17
3   L85: elif self.login_form.is_bound and self.login_form.is_valid():   đúng → 4   sai → 6
4   L86–88: self.login_form.save() … if self.login_form.email_change_requested:   sai → 17   đúng → 5
5   L89: messages.info(   → 17
6   L94: elif self.profile_form.is_bound and self.profile_form.is_valid():   đúng → 7   sai → 8
7   L95–97: self.profile_form.save() … request.user.log_action("pretalx.user.profil…   → 17
8   L98: elif (   sai → 10   đúng → 9
9   L103–111: token = self.token_form.save() … token.log_action(   → 17
10  L114: elif token_id := request.POST.get("tokenupgrade"):   đúng → 11   sai → 13
11  L115–116: token = request.user.api_tokens.filter(pk=to… … if token:   đúng → 12   sai → 17
12  L117–118: upgrade_token(token) … messages.success(request, _("The API token h…   → 17
13  L119: elif token_id := request.POST.get("revoke"):   đúng → 14   sai → 16
14  L120–122: with scopes_disabled(): … if token:   đúng → 15   sai → 17
15  L123–124: revoke_token(token) … messages.success(request, _("The API token w…   → 17
16  L126–127: messages.error(self.request, phrases.base.er… … return self.get(request, *args, **kwargs)   → EXIT
17  L128: return redirect(self.get_success_url())   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L82→L83 (Đúng)
  2. L82→L85 (Sai)
  3. L85→L86 (Đúng)
  4. L85→L94 (Sai)
  5. L88→L128 (Sai)
  6. L88→L89 (Đúng)
  7. L94→L95 (Đúng)
  8. L94→L98 (Sai)
  9. L98→L103 (Đúng)
  10. L98→L114 (Sai)
  11. L114→L115 (Đúng)
  12. L114→L119 (Sai)
  13. L116→L117 (Đúng)
  14. L116→L128 (Sai)
  15. L119→L120 (Đúng)
  16. L119→L126 (Sai)
  17. L122→L123 (Đúng)
  18. L122→L128 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U054_UserSettings_post.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.orga.views.person`
- Chữ ký gọi: `def post(self, request, *args, **kwargs)`
- Phương thức của lớp `UserSettings`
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
| `U054-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U054_UserSettings_post.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
