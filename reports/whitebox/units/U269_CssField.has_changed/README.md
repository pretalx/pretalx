# U269 · `CssField.has_changed`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/fields.py`](../../../../src/pretalx/common/forms/fields.py) dòng 238–242 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U269_CssField_has_changed.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U269_CssField_has_changed.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
238      def has_changed(self, initial, data):
239          if self.disabled:
240              return False
241          upload, text = self._unpack(data)
242          return upload is not None or text != self.widget.decompress(initial)[1]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L239: if self.disabled"}
  B2["L240: return False"]
  B3["L241–242: upload, text = self._unpack(d… … return upload is not None or …"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L239→L240 (Đúng) | U269-WB-02 |
| 2 | L239→L241 (Sai) | U269-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U269-WB-01 | disabled=False; initial=None; data=[<SimpleUploadedFile: a.css (text/plain)>, ''] | expected=True ¦ assert field.has_changed(initial, data) is expected | L239→L241 (Sai) | Pass |
| U269-WB-02 | disabled=True; initial=None; data=[None, 'changed {}'] | expected=False ¦ assert field.has_changed(initial, data) is expected | L239→L240 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U269-WB-01: `Unit/bo_test_c2/test_U269_CssField_has_changed.py::test_css_field_has_changed_branches[False-None-data1-True]`
- U269-WB-02: `Unit/bo_test_c2/test_U269_CssField_has_changed.py::test_css_field_has_changed_branches[True-None-data0-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
