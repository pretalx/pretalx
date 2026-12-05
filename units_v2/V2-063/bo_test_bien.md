# V2-063 · `CfPForm.clean_count_length_in` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/forms/cfp.py` (dòng 103–128)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_063_CfPForm_clean_count_length_in.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `self.instance.fields (key & config)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `self.cleaned_data["count_length_in"]`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `self.instance.fields (key & config)` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | length so với model_field.max_length (200): 199, 200, 201; len(fields): 0, 1 | Xét biên mạnh (OFAT) |
| `self.cleaned_data["count_length_in"]` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-063-BB-08 | Cận biên | max_length - 1 = 199 (hợp lệ) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 199}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-09 | Biên | max_length = 200 (đúng bằng giới hạn, hợp lệ) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 200}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-10 | Cận biên | max_length + 1 = 201 (vượt giới hạn 1 đơn vị) | get_length_field('title').max_length=200 | fields={'title': {'max_length': 201}}, count_length_in='chars' | Ném forms.ValidationError | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-11 | Biên | min_length = 200 (đúng bằng giới hạn, hợp lệ) | get_length_field('title').max_length=200 | fields={'title': {'min_length': 200, 'max_length': None}}, count_length_in='chars' | Trả về 'chars' | Đúng như kết quả mong đợi | Pass |
| V2-063-BB-12 | Cận biên | min_length = 201 (vượt giới hạn 1 đơn vị) | get_length_field('title').max_length=200 | fields={'title': {'min_length': 201, 'max_length': None}}, count_length_in='chars' | Ném forms.ValidationError | Đúng như kết quả mong đợi | Pass |
