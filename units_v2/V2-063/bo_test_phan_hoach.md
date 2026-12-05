# V2-063 · `CfPForm.clean_count_length_in` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/forms/cfp.py` (dòng 103–128)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_063_CfPForm_clean_count_length_in.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.instance.fields (key & config)`, `self.cleaned_data["count_length_in"]`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`self.instance.fields (key & config)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.cleaned_data["count_length_in"] | P1: khác 'chars' (vd 'words') → trả về ngay; P2: 'chars' → kiểm tra các trường | - | không có biên số – chỉ phân hoạch |
| self.instance.fields (key & config) | P1: rỗng; P2: khóa ngoài CONFIGURABLE_LENGTH_FIELDS → bỏ qua; P3: khóa trong CONFIGURABLE_LENGTH_FIELDS với model_field.max_length=None → bỏ qua; P4: khóa trong CONFIGURABLE_LENGTH_FIELDS với length <= max_length → hợp lệ | P5: khóa trong CONFIGURABLE_LENGTH_FIELDS với min_length > max_length hoặc max_length > model_field.max_length → ValidationError | length so với model_field.max_length (200): 199, 200, 201; len(fields): 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-063-BB-01 | count_length_in: P1 | instance.fields={'title': {'max_length': 500}} | cleaned_data={'count_length_in': 'words'} | Trả về 'words' (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-02 | count_length_in: P2; fields: P1 | instance.fields={} | cleaned_data={'count_length_in': 'chars'} | Trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-03 | count_length_in: P2; fields: P2 | instance.fields={'unknown_field': {'max_length': 9999}} | cleaned_data={'count_length_in': 'chars'} | Bỏ qua khóa ngoài danh sách, trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-04 | count_length_in: P2; fields: P3 | get_length_field('abstract').max_length=None; fields={'abstract': {'max_length': 5000}} | cleaned_data={'count_length_in': 'chars'} | Bỏ qua trường không có max_length, trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-05 | count_length_in: P2; fields: P4 | get_length_field('title').max_length=200; fields={'title': {'min_length': 10, 'max_length': 150}} | cleaned_data={'count_length_in': 'chars'} | Trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-06 | count_length_in: P2; fields: P5 (max_length vượt) | get_length_field('title').max_length=200; fields={'title': {'min_length': 10, 'max_length': 250}} | cleaned_data={'count_length_in': 'chars'} | Ném forms.ValidationError chứa 250 và 200 | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-07 | count_length_in: P2; fields: P5 (min_length vượt, max_length=None) | get_length_field('title').max_length=200; fields={'title': {'min_length': 220, 'max_length': None}} | cleaned_data={'count_length_in': 'chars'} | Ném forms.ValidationError chứa 220 và 200 | Đúng như kết quả mong đợi | Pass |
