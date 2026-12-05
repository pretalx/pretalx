# Bộ kiểm thử Hộp đen hợp nhất — V2-268 (`form_field_choices`)

- **File nguồn:** `src/pretalx/common/templatetags/history.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_268_form_field_choices.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `field` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(field.choices)` trên `ChoiceField`: 0 (biên dưới), 1 (cận biên dưới).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `field` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: forms.ChoiceField (hoặc lớp con không phải ModelChoiceField, VD MultipleChoiceField) → dict(field.choices); P2: forms.ModelChoiceField (hoặc ModelMultipleChoiceField) → {}; P3: đối tượng không phải forms.ChoiceField (VD forms.CharField, None) → {} | không có | `len(field.choices)` trên `ChoiceField`: 0 (biên dưới), 1 (cận biên dưới) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-268-BB-01` | Phân hoạch | field: P1 (ChoiceField) | Không | form_field_choices(forms.ChoiceField(choices=[("a", "Alpha"), ("b", "Beta")])) | {"a": "Alpha", "b": "Beta"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-02` | Phân hoạch | field: P1 (MultipleChoiceField) | Không | form_field_choices(forms.MultipleChoiceField(choices=[("x", "X")])) | {"x": "X"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-03` | Phân hoạch | field: P2 (ModelChoiceField) | Không | form_field_choices(forms.ModelChoiceField(queryset=None)) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-04` | Phân hoạch | field: P3 (CharField) | Không | form_field_choices(forms.CharField()) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-05` | Phân hoạch | field: P3 (None) | Không | form_field_choices(None) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-06` | Biên | len(field.choices) = 0 (biên dưới) | Không | form_field_choices(forms.ChoiceField(choices=[])) | {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-268-BB-07` | Cận biên | len(field.choices) = 1 (cận biên dưới) | Không | form_field_choices(forms.ChoiceField(choices=[("k", "Val")])) | {"k": "Val"} | Đúng như kết quả mong đợi | **Pass** |
