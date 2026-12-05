# U115 · `EnhancedSelectMixin.create_option`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/forms/widgets.py`](../../../../src/pretalx/common/forms/widgets.py) dòng 311–328 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 10 nút, E = 13 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 13 − 10 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 3 |
| File test | [`test_U115_EnhancedSelectMixin_create_option.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U115_EnhancedSelectMixin_create_option.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
311      def create_option(
312          self, name, value, label, selected, index, subindex=None, attrs=None
313      ):
314          option = super().create_option(
315              name, value, label, selected, index, subindex, attrs
316          )
317          if value and getattr(value, "instance", None):
318              if self.description_field and (
319                  description := getattr(value.instance, self.description_field, None)
320              ):
321                  option["attrs"]["data-description"] = description
322              if self.color_field and (
323                  color := getattr(value.instance, self.color_field, None)
324              ):
325                  option["attrs"]["data-color"] = color
326          elif self.color_field and callable(self.color_field):
327              option["attrs"]["data-color"] = self.color_field(value)
328          return option
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L314–317: if value and getattr(value, 'instance', None)"}
  B2{"L318: if self.description_field and (description := getattr(value…"}
  B3["L321: option[#quot;attrs#quot;][#quot;data-description#quot;] = description"]
  B4{"L322: if self.color_field and (color := getattr(value.instance, s…"}
  B5["L325: option[#quot;attrs#quot;][#quot;data-color#quot;] = color"]
  B6{"L326: if self.color_field and callable(self.color_field)"}
  B7["L327: option[#quot;attrs#quot;][#quot;data-color#quot;] = self.color_field(value)"]
  B8["L328: return option"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B6
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B8
  B5 --> B8
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L317→L318 (Đúng) | U115-WB-01 |
| 2 | L317→L326 (Sai) | U115-WB-02, U115-WB-03 |
| 3 | L318→L321 (Đúng) | U115-WB-01 |
| 4 | L318→L322 (Sai) | U115-WB-01 |
| 5 | L322→L325 (Đúng) | U115-WB-01 |
| 6 | L322→L328 (Sai) | U115-WB-01 |
| 7 | L326→L327 (Đúng) | U115-WB-02 |
| 8 | L326→L328 (Sai) | U115-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U115-WB-01 | Kịch bản dựng trong test: enhanced select mixin create option with instance fields | assert opt_both["attrs"]["data-description"] == "Desc"; assert opt_both["attrs"]["data-color"] == "#fff"; assert "data-description" not in opt_empty["attrs"]; … (+3 assert) | L317→L318 (Đúng); L318→L321 (Đúng); L318→L322 (Sai); L322→L325 (Đúng); L322→L328 (Sai) | Pass |
| U115-WB-02 | value=''; color_field=<function <lambda> at 0x00000229EA73A340> | expected_color='c-' ¦ assert "data-color" not in option["attrs"]; assert option["attrs"]["data-color"] == expected_color | L317→L326 (Sai); L326→L327 (Đúng) | Pass |
| U115-WB-03 | value='plain'; color_field='color_attr' | expected_color=None ¦ assert "data-color" not in option["attrs"]; assert option["attrs"]["data-color"] == expected_color | L317→L326 (Sai); L326→L328 (Sai) | Pass |

Test tương ứng (pytest node id):

- U115-WB-01: `Unit/bo_test_c2/test_U115_EnhancedSelectMixin_create_option.py::test_enhanced_select_mixin_create_option_with_instance_fields`
- U115-WB-02: `Unit/bo_test_c2/test_U115_EnhancedSelectMixin_create_option.py::test_enhanced_select_mixin_create_option_without_instance[-<lambda>-c-]`
- U115-WB-03: `Unit/bo_test_c2/test_U115_EnhancedSelectMixin_create_option.py::test_enhanced_select_mixin_create_option_without_instance[plain-color_attr-None]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
