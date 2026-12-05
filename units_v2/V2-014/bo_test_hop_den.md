# Bộ kiểm thử Hộp đen hợp nhất — V2-014 (`RequestRequire.__init__`)

- **File nguồn:** `src/pretalx/cfp/forms.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_014_RequestRequire___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `min_length / max_length` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0 (coi như không đặt), 1.
  - `cfp.tag_limits (min,max)` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `Input [self] → visibility của field`, `field có trong form`, `count_length_in`, `field 'tags'`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Input [self] → visibility của field` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: 'required'; P2: 'optional'; P3: 'do_not_ask' (xóa field) | - | Không có biên số – chỉ phân hoạch |
| `field có trong form` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có | P2: không có (bỏ qua) | Không có biên số – chỉ phân hoạch |
| `min_length / max_length` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: chỉ min; P2: chỉ max; P3: cả hai; P4: không có (None/0) | - | 0 (coi như không đặt), 1 |
| `count_length_in` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: 'chars'; P2: 'words' | - | Không có biên số – chỉ phân hoạch |
| `cfp.tag_limits (min,max)` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: (None,None) + có help_text gốc; P2: (None,None) không help; P3: có min/max | - | 0, 1 |
| `field 'tags'` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có; P2: không | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U061-BB-01` | Phân hoạch | visibility của field: P1; field có trong form: P1; min_length / max_length: P3; count_length_in: P1; cfp.tag_limits (min,max): P3; field 'tags': P1 | cfp.fields['abstract']={'visibility':'required','min_length':10,'max_length':100}; count_length_in='chars'; tag_limits=(1,3); form có field tags | khởi tạo form | fields['abstract'].required True và widget.is_required True; widget.attrs data-minlength=10, data-maxlength=100, data-count-in='chars'; validators có partial validate_field_length; help_text chứa 'Please write between 10 and 100 characters.'; tags có validator validate_tag_count, help_text kết thúc 'Please select between 1 and 3 tags.' và đã strip() | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-02` | Phân hoạch | visibility của field: P2; field có trong form: P1; min_length / max_length: P1; count_length_in: P2; cfp.tag_limits (min,max): P1; field 'tags': P1 | abstract visibility 'optional', min_length=5, không max; count_length_in='words'; tag_limits=(None,None), field tags có help_text 'Pick tags' | khởi tạo form | fields['abstract'].required False; attrs có data-minlength=5, data-count-in='words', không có data-maxlength; help_text chứa 'Please write at least 5 words.'; tags help_text == 'Pick tags', không validator | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-03` | Phân hoạch | visibility của field: P1; field có trong form: P1; min_length / max_length: P2; count_length_in: P1; cfp.tag_limits (min,max): P2; field 'tags': P1 | abstract required, chỉ max_length=50; chars; tag_limits=(None,None), field tags không có help_text | khởi tạo form | attrs có data-maxlength=50, không có data-minlength; help_text chứa 'Please write at most 50 characters.'; tags không có validator, help_text không đổi (rỗng) | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-04` | Phân hoạch | visibility của field: P2; field có trong form: P1; min_length / max_length: P4; field 'tags': P2 | abstract optional, không min/max; form không có field 'tags' | khởi tạo form | Không thêm attrs data-* và validator độ dài; help_text abstract không đổi; không lỗi do thiếu tags | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-05` | Phân hoạch | visibility của field: P3 | visibility 'do_not_ask' cho abstract | khởi tạo form | 'abstract' không còn trong form.fields | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-06` | Phân hoạch | visibility của field: P1; field có trong form: P2 | visibility required cho key trong request_require nhưng không có trong form | khởi tạo form | Không lỗi, bỏ qua key đó | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-07` | Biên | min_length / max_length: P4 (biên min/max=0) | abstract min_length=0, max_length=0 | khởi tạo form | Không thêm attrs data-* và validator độ dài | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-08` | Cận biên | min_length / max_length: P1 (cận biên min=1) | abstract min_length=1, không max, chars | khởi tạo form | attrs data-minlength=1, data-count-in='chars'; help_text chứa 'Please write at least 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
