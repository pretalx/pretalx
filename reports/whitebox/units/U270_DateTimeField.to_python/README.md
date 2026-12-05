# U270 · `DateTimeField.to_python`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/fields.py`](../../../../src/pretalx/common/forms/fields.py) dòng 377–386 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U270_DateTimeField_to_python.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U270_DateTimeField_to_python.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
377      def to_python(self, value):
378          result = super().to_python(value)
379          if result is not None:
380              try:
381                  result.astimezone(dt.UTC)
382              except OverflowError:
383                  raise ValidationError(
384                      self.error_messages["invalid"], code="invalid"
385                  ) from None
386          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L378–379: if result is not None"}
  B2["L380–381: try: … result.astimezone(dt.UTC)"]
  B3["L382–383: except OverflowError: … raise ValidationError("]
  B4["L386: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B4
  B2 --> B4
  B3 --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L379→L380 (Đúng) | U270-WB-01 |
| 2 | L379→L386 (Sai) | U270-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U270-WB-01 | Kịch bản dựng trong test: datetime field to python branches | assert field.to_python(None) is None; assert field.to_python("2025-05-01T12:00:00Z") == valid_dt; assert exc.value.code == "invalid"; … (+1 assert) | L379→L380 (Đúng); L379→L386 (Sai) | Pass |

Test tương ứng (pytest node id):

- U270-WB-01: `Unit/bo_test_c2/test_U270_DateTimeField_to_python.py::test_datetime_field_to_python_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
