# Kiểm thử Hộp đen hợp nhất — V2-014 (`RequestRequire.__init__`)

- **File nguồn:** `src/pretalx/cfp/forms.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_014_RequestRequire___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Giới hạn độ dài tối thiểu của trường (`min_length`) | Số nguyên (bước nhảy 1) | 10 | 0 (coi như không đặt; không thể < 0), 1 |
| Giới hạn độ dài tối đa của trường (`max_length`) | Số nguyên (bước nhảy 1) | 100 | 0 (coi như không đặt; không thể < 0), 1 |
| Giới hạn số thẻ tối thiểu | Số nguyên (bước nhảy 1) | 2 | 0 (coi như không đặt; không thể < 0), 1 |
| Giới hạn số thẻ tối đa | Số nguyên (bước nhảy 1) | 5 | 0 (coi như không đặt; không thể < 0), 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Mức hiển thị của trường (`visibility`), Sự tồn tại của trường trong form, Đơn vị đếm độ dài (`count_length_in`), Trường thẻ (`tags`) trong form, Văn bản hướng dẫn gốc của trường thẻ (`original_help_text`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Mức hiển thị của trường (`visibility`) | P1: `'required'` (bắt buộc); P2: `'optional'` (tùy chọn); P3: `'do_not_ask'` (xóa trường) | — |
| Sự tồn tại của trường trong form | P1: có trong form; P2: không có trong form (bỏ qua) | — |
| Giới hạn độ dài tối thiểu của trường (`min_length`) | P1: có giá trị dương; P2: không đặt (`None` hoặc `0`) | — |
| Giới hạn độ dài tối đa của trường (`max_length`) | P1: có giá trị dương; P2: không đặt (`None` hoặc `0`) | — |
| Đơn vị đếm độ dài (`count_length_in`) | P1: `'chars'` (ký tự); P2: `'words'` (từ) | — |
| Trường thẻ (`tags`) trong form | P1: có trong form; P2: không có trong form | — |
| Giới hạn số thẻ tối thiểu | P1: có giá trị dương; P2: không đặt (`None` hoặc `0`) | — |
| Giới hạn số thẻ tối đa | P1: có giá trị dương; P2: không đặt (`None` hoặc `0`) | — |
| Văn bản hướng dẫn gốc của trường thẻ (`original_help_text`) | P1: có sẵn văn bản gốc; P2: rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-014-BB-01` | Phân hoạch | visibility: P1; tồn tại trong form: P1; min_length: P1; max_length: P1; count_length_in: P1; trường tags: P1; giới hạn thẻ tối thiểu: P1; giới hạn thẻ tối đa: P1; hướng dẫn gốc tags: P2 | cfp.fields['abstract']={'visibility':'required','min_length':10,'max_length':100}; count_length_in='chars'; tag_limits=(1,3); form có field tags | khởi tạo form | fields['abstract'].required True và widget.is_required True; widget.attrs data-minlength=10, data-maxlength=100, data-count-in='chars'; validators có partial validate_field_length; help_text chứa 'Please write between 10 and 100 characters.'; tags có validator validate_tag_count, help_text kết thúc 'Please select between 1 and 3 tags.' và đã strip() | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-02` | Phân hoạch | visibility: P2; tồn tại trong form: P1; min_length: P1; max_length: P2; count_length_in: P2; trường tags: P1; giới hạn thẻ tối thiểu: P2; giới hạn thẻ tối đa: P2; hướng dẫn gốc tags: P1 | abstract visibility 'optional', min_length=5, không max; count_length_in='words'; tag_limits=(None,None), field tags có help_text 'Pick tags' | khởi tạo form | fields['abstract'].required False; attrs có data-minlength=5, data-count-in='words', không có data-maxlength; help_text chứa 'Please write at least 5 words.'; tags help_text == 'Pick tags', không validator | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-03` | Phân hoạch | visibility: P1; tồn tại trong form: P1; min_length: P2; max_length: P1; count_length_in: P1; trường tags: P1; giới hạn thẻ tối thiểu: P2; giới hạn thẻ tối đa: P2; hướng dẫn gốc tags: P2 | abstract required, chỉ max_length=50; chars; tag_limits=(None,None), field tags không có help_text | khởi tạo form | attrs có data-maxlength=50, không có data-minlength; help_text chứa 'Please write at most 50 characters.'; tags không có validator, help_text không đổi (rỗng) | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-04` | Phân hoạch | visibility: P2; tồn tại trong form: P1; min_length: P2; max_length: P2; trường tags: P2 | abstract optional, không min/max; form không có field 'tags' | khởi tạo form | Không thêm attrs data-* và validator độ dài; help_text abstract không đổi; không lỗi do thiếu tags | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-05` | Phân hoạch | visibility: P3 | visibility 'do_not_ask' cho abstract | khởi tạo form | 'abstract' không còn trong form.fields | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-06` | Phân hoạch | visibility: P1; tồn tại trong form: P2 | visibility required cho key trong request_require nhưng không có trong form | khởi tạo form | Không lỗi, bỏ qua key đó | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-07` | Biên | min_length = 0; max_length = 0 (biên không đặt) | abstract min_length=0, max_length=0 | khởi tạo form | Không thêm attrs data-* và validator độ dài | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-08` | Cận biên | min_length = 1 (cận biên dưới dương, max_length=None) | abstract min_length=1, không max, chars | khởi tạo form | attrs data-minlength=1, data-count-in='chars'; help_text chứa 'Please write at least 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-09` | Cận biên | max_length = 1 (cận biên dưới dương, min_length=None) | abstract max_length=1, không min, chars | khởi tạo form | attrs data-maxlength=1, data-count-in='chars'; help_text chứa 'Please write at most 1 characters.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-10` | Biên | giới hạn thẻ tối thiểu = 0; giới hạn thẻ tối đa = 0 (biên không đặt) | tag_limits=(0, 0), field tags có help_text 'Pick tags' | khởi tạo form | Không thêm validator validate_tag_count; tags.help_text giữ nguyên 'Pick tags' | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-11` | Cận biên | giới hạn thẻ tối thiểu = 1 (cận biên dưới dương, tối đa=None) | tag_limits=(1, None), field tags không có help_text | khởi tạo form | Thêm validator validate_tag_count; tags.help_text chứa 'Please select at least 1 tags.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-014-BB-12` | Cận biên | giới hạn thẻ tối đa = 1 (cận biên dưới dương, tối thiểu=None) | tag_limits=(None, 1), field tags không có help_text | khởi tạo form | Thêm validator validate_tag_count; tags.help_text chứa 'Please select at most 1 tags.' | Đúng như kết quả mong đợi | **Pass** |
