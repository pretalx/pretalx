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
- Mã unit: `V2-016`
- Tên unit: `ProfileView.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/cfp/views/user.py`, dòng `141`–`199`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 140 |     @transaction.atomic
 141 |     def post(self, request, *args, **kwargs):
 142 |         if request.POST.get("form") == "cancel_email_change":
 143 |             cancel_email_change(request.user)
 144 |             messages.success(request, phrases.base.email_change_cancelled)
 145 |             return redirect("cfp:event.user.view", event=self.request.event.slug)
 146 |         if self.login_form.is_bound and self.login_form.is_valid():
 147 |             speaker = self.request.user.get_speaker(self.request.event)
 148 |             old_data = (
 149 |                 SpeakerProfile.objects.with_user_data()
 150 |                 .get(pk=speaker.pk)
 151 |                 .get_instance_data()
 152 |             )
 153 |             self.login_form.save()
 154 |             if self.login_form.email_change_requested:
 155 |                 messages.info(
 156 |                     request,
 157 |                     phrases.base.email_confirmation_sent
 158 |                     % {"email": self.login_form.cleaned_data["email"]},
 159 |                 )
 160 |             if "contact_email" in self.login_form.changed_data:
 161 |                 speaker.log_action(
 162 |                     "pretalx.user.profile.update",
 163 |                     person=request.user,
 164 |                     old_data=old_data,
 165 |                     new_data=speaker.get_instance_data(),
 166 |                 )
 167 |         elif self.profile_form.is_bound and self.profile_form.is_valid():
 168 |             speaker = self.request.user.get_speaker(self.request.event)
 169 |             old_data = (
 170 |                 SpeakerProfile.objects.with_user_data()
 171 |                 .get(pk=speaker.pk)
 172 |                 .get_instance_data()
 173 |             )
 174 |             self.profile_form.save()
 175 |             if self.profile_form.has_changed():
 176 |                 new_data = self.profile_form.instance.get_instance_data()
 177 |                 speaker.log_action(
 178 |                     "pretalx.user.profile.update",
 179 |                     person=request.user,
 180 |                     old_data=old_data,
 181 |                     new_data=new_data,
 182 |                 )
 183 |         elif self.questions_form.is_bound and self.questions_form.is_valid():
 184 |             speaker = self.request.user.get_speaker(self.request.event)
 185 |             old_questions_data = self.questions_form.serialize_answers()
 186 |             self.questions_form.save()
 187 |             if self.questions_form.has_changed():
 188 |                 new_questions_data = self.questions_form.serialize_answers()
 189 |                 speaker.log_action(
 190 |                     "pretalx.user.profile.update",
 191 |                     person=request.user,
 192 |                     old_data=old_questions_data,
 193 |                     new_data=new_questions_data,
 194 |                 )
 195 |         else:
 196 |             return super().get(request, *args, **kwargs)
 197 | 
 198 |         messages.success(self.request, phrases.base.saved)
 199 |         return redirect("cfp:event.user.view", event=self.request.event.slug)
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 8 (Tổng nhánh C2: 16; N = 17, E = 24, V(G) = 9)

START → 1
1   L142: if request.POST.get("form") == "cancel_email_change":   đúng → 2   sai → 3
2   L143–145: cancel_email_change(request.user) … return redirect("cfp:event.user.view", event…   → EXIT
3   L146: if self.login_form.is_bound and self.login_form.is_valid():   đúng → 4   sai → 8
4   L147–154: speaker = self.request.user.get_speaker(self… … if self.login_form.email_change_requested:   đúng → 5   sai → 6
5   L155: messages.info(   → 6
6   L160: if "contact_email" in self.login_form.changed_data:   sai → 15   đúng → 7
7   L161: speaker.log_action(   → 15
8   L167: elif self.profile_form.is_bound and self.profile_form.is_valid():   sai → 11   đúng → 9
9   L168–175: speaker = self.request.user.get_speaker(self… … if self.profile_form.has_changed():   đúng → 10   sai → 15
10  L176–177: new_data = self.profile_form.instance.get_in… … speaker.log_action(   → 15
11  L183: elif self.questions_form.is_bound and self.questions_form.is_valid():   đúng → 12   sai → 14
12  L184–187: speaker = self.request.user.get_speaker(self… … if self.questions_form.has_changed():   đúng → 13   sai → 15
13  L188–189: new_questions_data = self.questions_form.ser… … speaker.log_action(   → 15
14  L196: return super().get(request, *args, **kwargs)   → EXIT
15  L198–199: messages.success(self.request, phrases.base.… … return redirect("cfp:event.user.view", event…   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L142→L143 (Đúng)
  2. L142→L146 (Sai)
  3. L146→L147 (Đúng)
  4. L146→L167 (Sai)
  5. L154→L155 (Đúng)
  6. L154→L160 (Sai)
  7. L160→L161 (Đúng)
  8. L160→L198 (Sai)
  9. L167→L168 (Đúng)
  10. L167→L183 (Sai)
  11. L175→L176 (Đúng)
  12. L175→L198 (Sai)
  13. L183→L184 (Đúng)
  14. L183→L196 (Sai)
  15. L187→L188 (Đúng)
  16. L187→L198 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_016_ProfileView_post.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.cfp.views.user`
- Chữ ký gọi: `def post(self, request, *args, **kwargs)`
- Phương thức của lớp `ProfileView`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.cfp.views.user import ProfileView; ProfileView.post(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `6` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): cancel_email_change | truy cập CSDL qua ORM/transaction (thay bằng stub): SpeakerProfile.objects.with_user_data().get(pk=speaker.pk).…, SpeakerProfile.objects.with_user_data().get, SpeakerProfile.objects.with_user_data, @transaction.atomic | phương thức lớp cha qua super() (thay bằng stub): super().get | phương thức/thuộc tính của self/cls (đối tượng giả): self.login_form.is_valid, self.request.user.get_speaker, self.login_form.save, self.profile_form.is_valid, self.profile_form.save, self.profile_form.has_changed, … (+5) | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.POST.get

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
| `V2-016-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_016_ProfileView_post.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
