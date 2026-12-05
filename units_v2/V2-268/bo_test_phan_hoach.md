# V2-268 · `form_field_choices` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 33–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_268_form_field_choices.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``field``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``field``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `field` | P1: `forms.ChoiceField` (hoặc lớp con không phải `ModelChoiceField`, VD `MultipleChoiceField`) → `dict(field.choices)`; P2: `forms.ModelChoiceField` (hoặc `ModelMultipleChoiceField`) → `{}`; P3: đối tượng không phải `forms.ChoiceField` (VD `forms.CharField`, `None`) → `{}` | không có | `len(field.choices)` trên `ChoiceField`: 0 (biên dưới), 1 (cận biên dưới) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-268-BB-01 | `field`: P1 (`ChoiceField`) | Không | `form_field_choices(forms.ChoiceField(choices=[("a", "Alpha"), ("b", "Beta")]))` | `{"a": "Alpha", "b": "Beta"}` | Đúng như kết quả mong đợi | Pass |
| V2-268-BB-02 | `field`: P1 (`MultipleChoiceField`) | Không | `form_field_choices(forms.MultipleChoiceField(choices=[("x", "X")]))` | `{"x": "X"}` | Đúng như kết quả mong đợi | Pass |
| V2-268-BB-03 | `field`: P2 (`ModelChoiceField`) | Không | `form_field_choices(forms.ModelChoiceField(queryset=None))` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-268-BB-04 | `field`: P3 (`CharField`) | Không | `form_field_choices(forms.CharField())` | `{}` | Đúng như kết quả mong đợi | Pass |
| V2-268-BB-05 | `field`: P3 (`None`) | Không | `form_field_choices(None)` | `{}` | Đúng như kết quả mong đợi | Pass |
