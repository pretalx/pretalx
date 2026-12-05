# U248 · `get_field_label`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 839–847 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U248_get_field_label.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U248_get_field_label.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
839  def get_field_label(field_key, model):
840      if label := cfp_field_labels().get(field_key):
841          return label
842      try:
843          field = model._meta.get_field(field_key)
844      except FieldDoesNotExist:
845          return field_key.replace("_", " ").title()
846      else:
847          return field.verbose_name
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L840: if (label := cfp_field_labels().get(field_key))"}
  B2["L841: return label"]
  B3["L842–847: try: … return field.verbose_name"]
  B4["L844–845: except FieldDoesNotExist: … return field_key.replace(#quo…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L840→L841 (Đúng) | U248-WB-01 |
| 2 | L840→L842 (Sai) | U248-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U248-WB-01 | Kịch bản dựng trong test: branches | assert get_field_label("title", model) == "Talk Title"; assert get_field_label("duration", model) == "Duration Verbose"; assert get_field_label("custom_field_name", model) == "Custom Field Name" | L840→L841 (Đúng); L840→L842 (Sai) | Pass |

Test tương ứng (pytest node id):

- U248-WB-01: `Unit/bo_test_c2/test_U248_get_field_label.py::test_get_field_label_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
