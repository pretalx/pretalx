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
- Mã unit: `U008`
- Tên unit: `SubmissionContent.form_valid`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/submission.py`, dòng `675`–`746`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 674 |     @transaction.atomic()
 675 |     def form_valid(self, form):
 676 |         created = form.instance._state.adding
 677 |         speaker_form = self.new_speaker_form
 678 |         if speaker_form and not speaker_form.is_valid():
 679 |             return self.form_invalid(form)
 680 |         if not self._questions_form.is_valid():
 681 |             messages.error(self.request, phrases.base.error_saving_changes)
 682 |             return self.get(self.request, *self.args, **self.kwargs)
 683 |         if not created and self._formset and not self._formset.is_valid():
 684 |             messages.error(self.request, phrases.base.error_saving_changes)
 685 |             return self.get(self.request, *self.args, **self.kwargs)
 686 |         self.object = form.instance
 687 | 
 688 |         old_submission_data = {}
 689 |         old_questions_data = {}
 690 |         if not created:
 691 |             old_submission = Submission.objects.get(pk=form.instance.pk)
 692 |             old_submission_data = old_submission.get_instance_data() or {}
 693 |             old_questions_data = self._questions_form.serialize_answers() or {}
 694 | 
 695 |         form.instance.event = self.request.event
 696 | 
 697 |         if created:
 698 |             try:
 699 |                 create_submission(
 700 |                     submission=form.instance,
 701 |                     user=self.request.user,
 702 |                     orga=True,
 703 |                     tags=form.cleaned_data.get("tags"),
 704 |                 )
 705 |             except SubmissionError as e:
 706 |                 messages.error(self.request, str(e))
 707 |                 self.object = None
 708 |                 return self.form_invalid(form)
 709 |             self.object = form.instance
 710 |             result = redirect(self.get_success_url())
 711 |         else:
 712 |             result = super().form_valid(form, skip_logging=True)
 713 |             self.object = form.instance
 714 |         if (scheduling := form.scheduling_kwargs()) is not None:
 715 |             set_wip_slot(self.object, **scheduling)
 716 |         self._questions_form.save(submission=form.instance)
 717 | 
 718 |         if created:
 719 |             if speaker_form and speaker_form.has_speaker_data:
 720 |                 try:
 721 |                     speaker_form.add_speaker_to(form.instance, user=self.request.user)
 722 |                 except SendMailException as exception:
 723 |                     messages.error(self.request, str(exception))
 724 |         elif self._formset:
 725 |             save_related_formset(
 726 |                 self._formset, parent=form.instance, fk_field="submission"
 727 |             )
 728 | 
 729 |         if message := self.messages.get(self.permission_action):
 730 |             messages.success(self.request, message)
 731 | 
 732 |         if not created and (
 733 |             form.has_changed()
 734 |             or self._questions_form.has_changed()
 735 |             or (self._formset and self._formset.has_changed())
 736 |         ):
 737 |             new_submission_data = form.instance.get_instance_data() or {}
 738 |             new_questions_data = self._questions_form.serialize_answers() or {}
 739 |             form.instance.log_action(
 740 |                 ".update",
 741 |                 person=self.request.user,
 742 |                 orga=True,
 743 |                 old_data=json_roundtrip(old_submission_data | old_questions_data),
 744 |                 new_data=json_roundtrip(new_submission_data | new_questions_data),
 745 |             )
 746 |         return result
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 11 (Tổng nhánh C2: 22; N = 27, E = 37, V(G) = 12)

START → 1
1   L676–678: created = form.instance._state.adding … if speaker_form and not speaker_form.is_vali…   đúng → 2   sai → 3
2   L679: return self.form_invalid(form)   → EXIT
3   L680: if not self._questions_form.is_valid():   đúng → 4   sai → 5
4   L681–682: messages.error(self.request, phrases.base.er… … return self.get(self.request, *self.args, **…   → EXIT
5   L683: if not created and self._formset and not self._formset.is_valid():   đúng → 6   sai → 7
6   L684–685: messages.error(self.request, phrases.base.er… … return self.get(self.request, *self.args, **…   → EXIT
7   L686–690: self.object = form.instance … if not created:   đúng → 8   sai → 9
8   L691–693: old_submission = Submission.objects.get(pk=f… … old_questions_data = self._questions_form.se…   → 9
9   L695–697: form.instance.event = self.request.event … if created:   đúng → 10   sai → 12
10  L698–710: try: … result = redirect(self.get_success_url())   → 13
11  L705–708: except SubmissionError as e: … return self.form_invalid(form)   → EXIT
12  L712–713: result = super().form_valid(form, skip_loggi… … self.object = form.instance   → 13
13  L714: if (scheduling := form.scheduling_kwargs()) is not None:   đúng → 14   sai → 15
14  L715: set_wip_slot(self.object, **scheduling)   → 15
15  L716–718: self._questions_form.save(submission=form.in… … if created:   đúng → 16   sai → 19
16  L719: if speaker_form and speaker_form.has_speaker_data:   đúng → 17   sai → 21
17  L720–721: try: … speaker_form.add_speaker_to(form.instance, u…   → 21
18  L722–723: except SendMailException as exception: … messages.error(self.request, str(exception))   → 21
19  L724: elif self._formset:   đúng → 20   sai → 21
20  L725: save_related_formset(   → 21
21  L729: if message := self.messages.get(self.permission_action):   đúng → 22   sai → 23
22  L730: messages.success(self.request, message)   → 23
23  L732: if not created and (   đúng → 24   sai → 25
24  L737–739: new_submission_data = form.instance.get_inst… … form.instance.log_action(   → 25
25  L746: return result   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L678→L679 (Đúng)
  2. L678→L680 (Sai)
  3. L680→L681 (Đúng)
  4. L680→L683 (Sai)
  5. L683→L684 (Đúng)
  6. L683→L686 (Sai)
  7. L690→L691 (Đúng)
  8. L690→L695 (Sai)
  9. L697→L698 (Đúng)
  10. L697→L712 (Sai)
  11. L714→L715 (Đúng)
  12. L714→L716 (Sai)
  13. L718→L719 (Đúng)
  14. L718→L724 (Sai)
  15. L719→L720 (Đúng)
  16. L719→L729 (Sai)
  17. L724→L725 (Đúng)
  18. L724→L729 (Sai)
  19. L729→L730 (Đúng)
  20. L729→L732 (Sai)
  21. L732→L737 (Đúng)
  22. L732→L746 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.orga.views.submission`
- Chữ ký gọi: `def form_valid(self, form)`
- Phương thức của lớp `SubmissionContent`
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
| `U008-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
