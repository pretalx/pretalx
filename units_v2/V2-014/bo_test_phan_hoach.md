# U061 · `RequestRequire.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/forms.py` (dòng 103–158)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U061_RequestRequire___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `min_length / max_length`, `cfp.tag_limits (min,max)`, `Input [self] → visibility của field`, `field có trong form`, `count_length_in`, `field 'tags'`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`min_length / max_length`, `cfp.tag_limits (min,max)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [self] → visibility của field | P1: 'required'; P2: 'optional'; P3: 'do_not_ask' (xóa field) | - | không có biên số – chỉ phân hoạch |
| field có trong form | P1: có | P2: không có (bỏ qua) | không có biên số – chỉ phân hoạch |
| min_length / max_length | P1: chỉ min; P2: chỉ max; P3: cả hai; P4: không có (None/0) | - | 0 (coi như không đặt), 1 |
| count_length_in | P1: 'chars'; P2: 'words' | - | không có biên số – chỉ phân hoạch |
| cfp.tag_limits (min,max) | P1: (None,None) + có help_text gốc; P2: (None,None) không help; P3: có min/max | - | 0, 1 |
| field 'tags' | P1: có; P2: không | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U061-BB-01 | visibility của field: P1; field có trong form: P1; min_length / max_length: P3; count_length_in: P1; cfp.tag_limits (min,max): P3; field 'tags': P1 | cfp.fields['abstract']={'visibility':'required','min_length':10,'max_length':100}; count_length_in='chars'; tag_limits=(1,3); form có field tags | khởi tạo form | fields['abstract'].required True và widget.is_required True; widget.attrs data-minlength=10, data-maxlength=100, data-count-in='chars'; validators có partial validate_field_length; help_text chứa 'Please write between 10 and 100 characters.'; tags có validator validate_tag_count, help_text kết thúc 'Please select between 1 and 3 tags.' và đã strip() | Đúng như kết quả mong đợi | Pass |
| U061-BB-02 | visibility của field: P2; field có trong form: P1; min_length / max_length: P1; count_length_in: P2; cfp.tag_limits (min,max): P1; field 'tags': P1 | abstract visibility 'optional', min_length=5, không max; count_length_in='words'; tag_limits=(None,None), field tags có help_text 'Pick tags' | khởi tạo form | fields['abstract'].required False; attrs có data-minlength=5, data-count-in='words', không có data-maxlength; help_text chứa 'Please write at least 5 words.'; tags help_text == 'Pick tags', không validator | Đúng như kết quả mong đợi | Pass |
| U061-BB-03 | visibility của field: P1; field có trong form: P1; min_length / max_length: P2; count_length_in: P1; cfp.tag_limits (min,max): P2; field 'tags': P1 | abstract required, chỉ max_length=50; chars; tag_limits=(None,None), field tags không có help_text | khởi tạo form | attrs có data-maxlength=50, không có data-minlength; help_text chứa 'Please write at most 50 characters.'; tags không có validator, help_text không đổi (rỗng) | Đúng như kết quả mong đợi | Pass |
| U061-BB-04 | visibility của field: P2; field có trong form: P1; min_length / max_length: P4; field 'tags': P2 | abstract optional, không min/max; form không có field 'tags' | khởi tạo form | Không thêm attrs data-* và validator độ dài; help_text abstract không đổi; không lỗi do thiếu tags | Đúng như kết quả mong đợi | Pass |
| U061-BB-05 | visibility của field: P3 | visibility 'do_not_ask' cho abstract | khởi tạo form | 'abstract' không còn trong form.fields | Đúng như kết quả mong đợi | Pass |
| U061-BB-06 | visibility của field: P1; field có trong form: P2 | visibility required cho key trong request_require nhưng không có trong form | khởi tạo form | Không lỗi, bỏ qua key đó | Đúng như kết quả mong đợi | Pass |
