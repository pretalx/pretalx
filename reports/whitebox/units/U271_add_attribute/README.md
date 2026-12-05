# U271 · `add_attribute`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 4/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/widgets.py`](../../../../src/pretalx/common/forms/widgets.py) dòng 28–33 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 1 |
| File test | [`test_common_forms_widgets_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_forms_widgets_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
28  def add_attribute(attrs, attr, css_class):
29      attrs = attrs or {}
30      class_str = (attrs.get(attr, "") or "").strip()
31      class_str += " " + css_class
32      attrs[attr] = class_str.strip()
33      return attrs
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L29–33: attrs = attrs or {} … return attrs"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `attrs` (L29) | toán hạng or | Đúng: U271-WB-01 | Sai: U271-WB-01 |
| 2 | `attrs.get(attr, "")` (L30) | toán hạng or | Đúng: U271-WB-01 | Sai: U271-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U271-WB-01 | Kịch bản dựng trong test: creates dict and handles missing none and existing | assert widgets_mod.add_attribute(None, "class", "new-cls") == {"class": "new-cls"}; assert widgets_mod.add_attribute({"class": None}, "class", "new-cls") == { "class": "new-cls" }; assert widgets_mod.add_attribute({"class": " base "}, "class", "extra") == { "class": "base extra" } | attrs = Sai; attrs = Đúng; attrs.get(attr, "") = Sai; attrs.get(attr, "") = Đúng | Pass |

Test tương ứng (pytest node id):

- U271-WB-01: `Unit/whitebox/test_common_forms_widgets_units.py::test_add_attribute_creates_dict_and_handles_missing_none_and_existing`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
