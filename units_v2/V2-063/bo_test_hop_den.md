# Bộ kiểm thử Hộp đen hợp nhất — V2-063 (`CfPForm.clean_count_length_in`)

- **File nguồn:** `src/pretalx/orga/forms/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_063_CfPForm_clean_count_length_in.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.instance.fields (key & config)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: length so với model_field.max_length (200): 199, 200, 201; len(fields): 0, 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.cleaned_data["count_length_in"]`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.cleaned_data["count_length_in"]` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: khác 'chars' (vd 'words') → trả về ngay; P2: 'chars' → kiểm tra các trường | - | Không có biên số – chỉ phân hoạch |
| `self.instance.fields (key & config)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng; P2: khóa ngoài CONFIGURABLE_LENGTH_FIELDS → bỏ qua; P3: khóa trong CONFIGURABLE_LENGTH_FIELDS với model_field.max_length=None → bỏ qua; P4: khóa trong CONFIGURABLE_LENGTH_FIELDS với length <= max_length → hợp lệ | P5: khóa trong CONFIGURABLE_LENGTH_FIELDS với min_length > max_length hoặc max_length > model_field.max_length → ValidationError | length so với model_field.max_length (200): 199, 200, 201; len(fields): 0, 1 |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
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
