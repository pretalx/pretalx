# U209 · `PretalxTable._is_model_field`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 503–512 |
| Độ phức tạp Radon (CC) | 5 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U209_PretalxTable__is_model_field.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U209_PretalxTable__is_model_field.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
503      def _is_model_field(self, field_name):
504          """Check if field_name is a valid model field that can be used for ordering."""
505          if not hasattr(self, "Meta") or not hasattr(self.Meta, "model"):
506              return False
507          try:
508              self.Meta.model._meta.get_field(field_name)
509          except FieldDoesNotExist:
510              return False
511          else:
512              return True
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L505: if not hasattr(self, 'Meta') or not hasattr(self.Meta, 'mod…"}
  B2["L506: return False"]
  B3["L507–512: try: … return True"]
  B4["L509–510: except FieldDoesNotExist: … return False"]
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
| 1 | L505→L506 (Đúng) | U209-WB-01 |
| 2 | L505→L507 (Sai) | U209-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U209-WB-01 | Kịch bản dựng trong test: pretalx table is model field branches | assert table._is_model_field("title") is False; assert table._is_model_field("title") is True; assert table._is_model_field("unknown") is False | L505→L506 (Đúng); L505→L507 (Sai) | Pass |

Test tương ứng (pytest node id):

- U209-WB-01: `Unit/bo_test_c2/test_U209_PretalxTable__is_model_field.py::test_pretalx_table_is_model_field_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
