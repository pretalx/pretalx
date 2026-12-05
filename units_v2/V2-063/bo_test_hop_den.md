# Kiểm thử Hộp đen hợp nhất — V2-063 (`CfPForm.clean_count_length_in`)

- **File nguồn:** `src/pretalx/orga/forms/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_063_CfPForm_clean_count_length_in.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.instance.fields (key & config) | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | length so với model_field.max_length (200): 199, 200, 201; len(fields): 0, 1 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.cleaned_data["count_length_in"].

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.cleaned_data["count_length_in"] | P1: khác 'chars' (vd 'words') → trả về ngay; P2: 'chars' → kiểm tra các trường | — |
| Self.instance.fields (key & config) | P1: rỗng; P2: khóa ngoài CONFIGURABLE_LENGTH_FIELDS → bỏ qua; P3: khóa trong CONFIGURABLE_LENGTH_FIELDS với model_field.max_length=None → bỏ qua; P4: khóa trong CONFIGURABLE_LENGTH_FIELDS với length <= max_length → hợp lệ | P5: khóa trong CONFIGURABLE_LENGTH_FIELDS với min_length > max_length hoặc max_length > model_field.max_length → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-063-BB-01` | Phân hoạch | count_length_in: P1 | instance.fields={'title': {'max_length': 500}} | cleaned_data={'count_length_in': 'words'} | Trả về 'words' (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-02` | Phân hoạch | count_length_in: P2; fields: P1 | instance.fields={} | cleaned_data={'count_length_in': 'chars'} | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-03` | Phân hoạch | count_length_in: P2; fields: P2 | instance.fields={'unknown_field': {'max_length': 9999}} | cleaned_data={'count_length_in': 'chars'} | Bỏ qua khóa ngoài danh sách, trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-04` | Phân hoạch | count_length_in: P2; fields: P3 | get_length_field('abstract').max_length=None; fields={'abstract': {'max_length': 5000}} | cleaned_data={'count_length_in': 'chars'} | Bỏ qua trường không có max_length, trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-05` | Phân hoạch | count_length_in: P2; fields: P4 | get_length_field('title').max_length=200; fields={'title': {'min_length': 10, 'max_length': 150}} | cleaned_data={'count_length_in': 'chars'} | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-06` | Phân hoạch | count_length_in: P2; fields: P5 (max_length vượt) | get_length_field('title').max_length=200; fields={'title': {'min_length': 10, 'max_length': 250}} | cleaned_data={'count_length_in': 'chars'} | Ném forms.ValidationError chứa 250 và 200 | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-07` | Phân hoạch | count_length_in: P2; fields: P5 (min_length vượt, max_length=None) | get_length_field('title').max_length=200; fields={'title': {'min_length': 220, 'max_length': None}} | cleaned_data={'count_length_in': 'chars'} | Ném forms.ValidationError chứa 220 và 200 | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-08` | Cận biên | max_length - 1 = 199 (hợp lệ) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 199}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-09` | Biên | max_length = 200 (đúng bằng giới hạn, hợp lệ) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 200}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-10` | Cận biên | max_length + 1 = 201 (vượt giới hạn 1 đơn vị) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 201}}, count_length_in='chars' | Ném forms.ValidationError | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-11` | Biên | min_length = 200 (đúng bằng giới hạn, hợp lệ) | get_length_field('title').max_length=200 | fields={'title': {'min_length': 200, 'max_length': None}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | **Pass** |
| `V2-063-BB-12` | Cận biên | min_length = 201 (vượt giới hạn 1 đơn vị) | get_length_field('title').max_length=200 | fields={'title': {'min_length': 201, 'max_length': None}}, count_length_in='chars' | Ném forms.ValidationError | Đúng như kết quả mong đợi | **Pass** |
