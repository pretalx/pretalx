# U324 · `ImageField.validate`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/fields.py`](../../../../src/pretalx/common/forms/fields.py) dòng 181–185 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U324_ImageField_validate.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U324_ImageField_validate.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
181      def validate(self, value):
182          super().validate(value)
183          # We only need to validate newly uploaded images.
184          if isinstance(value, UploadedFile):
185              validate_image(value)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L182–184: if isinstance(value, UploadedFile)"}
  B2["L185: validate_image(value)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L184→L185 (Đúng) | U324-WB-01 |
| 2 | L184→thoát hàm (Sai) | U324-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U324-WB-01 | Kịch bản dựng trong test: image field validate calls validate image only for uploaded file | assert calls == []; assert calls == [uploaded] | L184→L185 (Đúng); L184→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U324-WB-01: `Unit/bo_test_c2/test_U324_ImageField_validate.py::test_image_field_validate_calls_validate_image_only_for_uploaded_file`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
