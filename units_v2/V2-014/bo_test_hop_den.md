# Kiểm thử Hộp đen hợp nhất — V2-014 (`RequestRequire.__init__`)

- **File nguồn:** `src/pretalx/cfp/forms.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_014_RequestRequire___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Min_length / max_length | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | 0 (coi như không đặt), 1 |
| Cfp.tag_limits (min,max) | int / miền có thứ tự (ε = 1) | mức bình thường giữa vùng hợp lệ | 0, 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Visibility của field, Field có trong form, Count_length_in, Field 'tags'.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Visibility của field | P1: 'required'; P2: 'optional'; P3: 'do_not_ask' (xóa field) | — |
| Field có trong form | P1: có | P2: không có (bỏ qua) |
| Min_length / max_length | P1: chỉ min; P2: chỉ max; P3: cả hai; P4: không có (None/0) | — |
| Count_length_in | P1: 'chars'; P2: 'words' | — |
| Cfp.tag_limits (min,max) | P1: (None,None) + có help_text gốc; P2: (None,None) không help; P3: có min/max | — |
| Field 'tags' | P1: có; P2: không | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U061-BB-01` | Phân hoạch | visibility của field: P1; field có trong form: P1; min_length / max_length: P3; count_length_in: P1; cfp.tag_limits (min,max): P3; field 'tags': P1 | cfp.fields['abstract']={'visibility':'required','min_length':10,'max_length':100}; count_length_in='chars'; tag_limits=(1,3); form có field tags | khởi tạo form | fields['abstract'].required True và widget.is_required True; widget.attrs data-minlength=10, data-maxlength=100, data-count-in='chars'; validators có partial validate_field_length; help_text chứa 'Please write between 10 and 100 characters.'; tags có validator validate_tag_count, help_text kết thúc 'Please select between 1 and 3 tags.' và đã strip() | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-02` | Phân hoạch | visibility của field: P2; field có trong form: P1; min_length / max_length: P1; count_length_in: P2; cfp.tag_limits (min,max): P1; field 'tags': P1 | abstract visibility 'optional', min_length=5, không max; count_length_in='words'; tag_limits=(None,None), field tags có help_text 'Pick tags' | khởi tạo form | fields['abstract'].required False; attrs có data-minlength=5, data-count-in='words', không có data-maxlength; help_text chứa 'Please write at least 5 words.'; tags help_text == 'Pick tags', không validator | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-03` | Phân hoạch | visibility của field: P1; field có trong form: P1; min_length / max_length: P2; count_length_in: P1; cfp.tag_limits (min,max): P2; field 'tags': P1 | abstract required, chỉ max_length=50; chars; tag_limits=(None,None), field tags không có help_text | khởi tạo form | attrs có data-maxlength=50, không có data-minlength; help_text chứa 'Please write at most 50 characters.'; tags không có validator, help_text không đổi (rỗng) | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-04` | Phân hoạch | visibility của field: P2; field có trong form: P1; min_length / max_length: P4; field 'tags': P2 | abstract optional, không min/max; form không có field 'tags' | khởi tạo form | Không thêm attrs data-* và validator độ dài; help_text abstract không đổi; không lỗi do thiếu tags | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-05` | Phân hoạch | visibility của field: P3 | visibility 'do_not_ask' cho abstract | khởi tạo form | 'abstract' không còn trong form.fields | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-06` | Phân hoạch | visibility của field: P1; field có trong form: P2 | visibility required cho key trong request_require nhưng không có trong form | khởi tạo form | Không lỗi, bỏ qua key đó | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-07` | Biên | min_length / max_length: P4 (biên min/max=0) | abstract min_length=0, max_length=0 | khởi tạo form | Không thêm attrs data-* và validator độ dài | Đúng như kết quả mong đợi | **Pass** |
| `U061-BB-08` | Cận biên | min_length / max_length: P1 (cận biên min=1) | abstract min_length=1, không max, chars | khởi tạo form | attrs data-minlength=1, data-count-in='chars'; help_text chứa 'Please write at least 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
