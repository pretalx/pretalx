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
- Mã unit: `V2-003`
- Tên unit: `SpeakerProfileForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/person/interfaces/forms/profile.py`, dòng `31`–`150`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  31 |     def __init__(
  32 |         self,
  33 |         *args,
  34 |         event,
  35 |         name=None,
  36 |         with_email=True,
  37 |         essential_only=False,
  38 |         is_orga=False,
  39 |         **kwargs,
  40 |     ):
  41 |         self.event = event
  42 |         self.essential_only = essential_only
  43 |         self.is_orga = is_orga
  44 |         instance = kwargs.get("instance")
  45 |         self.user = instance.user if instance else None
  46 |         self._show_email = with_email and instance is not None and not essential_only
  47 |         self._show_locale = (
  48 |             is_orga
  49 |             and not essential_only
  50 |             and instance is not None
  51 |             and len(event.named_locales) > 1
  52 |         )
  53 | 
  54 |         super().__init__(*args, **kwargs)
  55 | 
  56 |         if self.event and "availabilities" in self.fields:
  57 |             self.fields["availabilities"].event = self.event
  58 |             self.fields["availabilities"].instance = self.instance
  59 |             self.fields["availabilities"].set_initial_from_instance()
  60 |             self.initial["availabilities"] = self.fields["availabilities"].initial
  61 | 
  62 |         if self.instance and self.instance.name:
  63 |             name_initial = self.instance.name
  64 |         else:
  65 |             name_initial = name or (self.user.name if self.user else None)
  66 |         name_field = User._meta.get_field("name")
  67 |         self.fields["name"] = name_field.formfield(
  68 |             initial=name_initial,
  69 |             disabled=self.read_only,
  70 |             help_text=name_field.help_text,
  71 |         )
  72 |         self._update_cfp_texts("name")
  73 | 
  74 |         if self._show_email:
  75 |             email_field = self.fields["email"]
  76 |             account_email = self.user.email if self.user else None
  77 |             if account_email:
  78 |                 email_field.widget.attrs.setdefault("placeholder", account_email)
  79 |                 if not email_field.help_text:
  80 |                     email_field.help_text = _(
  81 |                         "Leave empty to use the account email address ({email})."
  82 |                     ).format(email=account_email)
  83 |         else:
  84 |             self.fields.pop("email", None)
  85 | 
  86 |         if self._show_locale:
  87 |             locale_field = self.fields["locale"]
  88 |             locale_names = dict(self.event.named_locales)
  89 |             fallback = self.user.locale if self.user else None
  90 |             if fallback not in self.event.locales:
  91 |                 fallback = self.event.locale
  92 |             locale_field.choices = [
  93 |                 (
  94 |                     "",
  95 |                     _("Automatic ({locale})").format(
  96 |                         locale=locale_names.get(fallback, fallback)
  97 |                     ),
  98 |                 ),
  99 |                 *self.event.named_locales,
 100 |             ]
 101 |         else:
 102 |             self.fields.pop("locale", None)
 103 | 
 104 |         if "avatar" in self.fields:
 105 |             current_picture = (
 106 |                 self.instance.profile_picture
 107 |                 if self.instance and not self.instance._state.adding
 108 |                 else None
 109 |             )
 110 |             self.fields["avatar"].user = self.user
 111 |             self.fields["avatar"].current_picture = current_picture
 112 |             self.fields["avatar"].upload_only = self.is_orga
 113 |             self.fields["avatar"].set_widget_data()
 114 | 
 115 |         if self.field_configuration:
 116 |             field_order = [
 117 |                 field_data["key"] for field_data in self.field_configuration.values()
 118 |             ]
 119 |             self._reorder_fields(field_order)
 120 |         else:
 121 |             for field_name, field in self.fields.items():
 122 |                 if label := cfp_field_label(self.event, field_name):
 123 |                     field.label = label
 124 | 
 125 |         if (
 126 |             "biography" in self.fields
 127 |             and self.user
 128 |             and not self.is_orga
 129 |             and not self.read_only
 130 |             and not getattr(self.instance, "biography", None)
 131 |         ):
 132 |             suggestions = list(
 133 |                 other_speaker_profiles(self.instance)
 134 |                 .filter(biography__gt="")
 135 |                 .values_list("pk", "event__name", "biography")
 136 |             )
 137 |             if suggestions:
 138 |                 self.fields["biography"].widget = BiographyWidget(
 139 |                     suggestions=[
 140 |                         {"id": pk, "event_name": event_name, "biography": bio}
 141 |                         for pk, event_name, bio in suggestions
 142 |                     ]
 143 |                 )
 144 | 
 145 |         if not self.is_orga:
 146 |             self.fields.pop("internal_notes", None)
 147 | 
 148 |         if self.is_bound and not self.is_valid() and "availabilities" in self.errors:
 149 |             self.data = self.data.copy()
 150 |             self.data["availabilities"] = self.initial["availabilities"]
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 15 (Tổng nhánh C2: 30; N = 31, E = 45, V(G) = 16)

START → 1
1   L41–56: self.event = event … if self.event and "availabilities" in self.f…   đúng → 2   sai → 3
2   L57–60: self.fields["availabilities"].event = self.e… … self.initial["availabilities"] = self.fields…   → 3
3   L62: if self.instance and self.instance.name:   đúng → 4   sai → 5
4   L63: name_initial = self.instance.name   → 6
5   L65: name_initial = name or (self.user.name if self.user else None)   → 6
6   L66–74: name_field = User._meta.get_field("name") … if self._show_email:   sai → 10   đúng → 7
7   L75–77: email_field = self.fields["email"] … if account_email:   sai → 11   đúng → 8
8   L78–79: email_field.widget.attrs.setdefault("placeho… … if not email_field.help_text:   sai → 11   đúng → 9
9   L80: email_field.help_text = _(   → 11
10  L84: self.fields.pop("email", None)   → 11
11  L86: if self._show_locale:   đúng → 12   sai → 15
12  L87–90: locale_field = self.fields["locale"] … if fallback not in self.event.locales:   đúng → 13   sai → 14
13  L91: fallback = self.event.locale   → 14
14  L92: locale_field.choices = [   → 16
15  L102: self.fields.pop("locale", None)   → 16
16  L104: if "avatar" in self.fields:   đúng → 17   sai → 18
17  L105–113: current_picture = ( … self.fields["avatar"].set_widget_data()   → 18
18  L115: if self.field_configuration:   đúng → 19   sai → 20
19  L116–119: field_order = [ … self._reorder_fields(field_order)   → 23
20  L121: for field_name, field in self.fields.items():   lặp → 21   thoát vòng lặp → 23
21  L122: if label := cfp_field_label(self.event, field_name):   sai → 20   đúng → 22
22  L123: field.label = label   → 20
23  L125: if (   đúng → 24   sai → 26
24  L132–137: suggestions = list( … if suggestions:   đúng → 25   sai → 26
25  L138: self.fields["biography"].widget = BiographyWidget(   → 26
26  L145: if not self.is_orga:   đúng → 27   sai → 28
27  L146: self.fields.pop("internal_notes", None)   → 28
28  L148: if self.is_bound and not self.is_valid() and "availabilities" in self.errors:   đúng → 29   sai → EXIT
29  L149–150: self.data = self.data.copy() … self.data["availabilities"] = self.initial["…   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L56→L57 (Đúng)
  2. L56→L62 (Sai)
  3. L62→L63 (Đúng)
  4. L62→L65 (Sai)
  5. L74→L75 (Đúng)
  6. L74→L84 (Sai)
  7. L77→L78 (Đúng)
  8. L77→L86 (Sai)
  9. L79→L80 (Đúng)
  10. L79→L86 (Sai)
  11. L86→L102 (Sai)
  12. L86→L87 (Đúng)
  13. L90→L91 (Đúng)
  14. L90→L92 (Sai)
  15. L104→L105 (Đúng)
  16. L104→L115 (Sai)
  17. L115→L116 (Đúng)
  18. L115→L121 (Sai)
  19. L121→L122 (lặp)
  20. L121→L125 (thoát vòng lặp)
  21. L122→L121 (Sai)
  22. L122→L123 (Đúng)
  23. L125→L132 (Đúng)
  24. L125→L145 (Sai)
  25. L137→L138 (Đúng)
  26. L137→L145 (Sai)
  27. L145→L146 (Đúng)
  28. L145→L148 (Sai)
  29. L148→L149 (Đúng)
  30. L148→thoát hàm (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_003_SpeakerProfileForm___init.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.person.interfaces.forms.profile`
- Chữ ký gọi: `def __init__(self, *args, event, name=None, with_email=True, essential_only=False, is_orga=False, **kwargs)`
- Phương thức của lớp `SpeakerProfileForm`
  - Hàm khởi tạo gốc: `def __init__(self, *args, event, name=None, with_email=True, essential_only=False, is_orga=False, **kwargs)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.person.interfaces.forms.profile import SpeakerProfileForm; SpeakerProfileForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `7` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): User._meta.get_field, other_speaker_profiles(self.instance).filter(biography__gt=…, BiographyWidget, cfp_field_label, other_speaker_profiles(self.instance).filter, other_speaker_profiles | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self._update_cfp_texts, self.fields['availabilities'].set_initial_from_instance, self.fields.pop, self.fields['avatar'].set_widget_data, self._reorder_fields, self.fields.items, … (+3) | gọi trên tham số đầu vào (driver truyền đối tượng giả): kwargs.get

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
| `V2-003-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_003_SpeakerProfileForm___init.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
