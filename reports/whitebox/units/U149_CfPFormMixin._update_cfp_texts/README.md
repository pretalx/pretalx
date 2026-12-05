# U149 · `CfPFormMixin._update_cfp_texts`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/forms.py`](../../../../src/pretalx/cfp/forms.py) dòng 77–90 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 8 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 10 − 8 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U149_CfPFormMixin__update_cfp_texts.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U149_CfPFormMixin__update_cfp_texts.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
77      def _update_cfp_texts(self, field_name):
78          field = self.fields.get(field_name)
79          if not field or not self.field_configuration:
80              return
81          field_data = self.field_configuration.get(field_name) or {}
82          field.original_help_text = field_data.get("help_text") or ""
83          if field.original_help_text:
84              field.help_text = rich_text(
85                  str(field.original_help_text)
86                  + " "
87                  + str(getattr(field, "added_help_text", ""))
88              )
89          if field_data.get("label"):
90              field.label = field_data["label"]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L78–79: if not field or not self.field_configuration"}
  B2["L80: return"]
  B3{"L81–83: if field.original_help_text"}
  B4["L84: field.help_text = rich_text("]
  B5{"L89: if field_data.get('label')"}
  B6["L90: field.label = field_data[#quot;label#quot;]"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> EXIT
  B6 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L79→L80 (Đúng) | U149-WB-01 |
| 2 | L79→L81 (Sai) | U149-WB-01 |
| 3 | L83→L84 (Đúng) | U149-WB-01 |
| 4 | L83→L89 (Sai) | U149-WB-01 |
| 5 | L89→L90 (Đúng) | U149-WB-01 |
| 6 | L89→thoát hàm (Sai) | U149-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U149-WB-01 | Kịch bản dựng trong test: cfp form mixin update cfp texts early returns and updates | assert form.fields["title"].label == "Custom Title"; assert "Custom" in str(form.fields["title"].help_text); assert form.fields["notes"].label == "Default Notes"; … (+1 assert) | L79→L80 (Đúng); L79→L81 (Sai); L83→L84 (Đúng); L83→L89 (Sai); L89→L90 (Đúng); L89→thoát hàm (Sai) | Pass |

Test tương ứng (pytest node id):

- U149-WB-01: `Unit/bo_test_c2/test_U149_CfPFormMixin__update_cfp_texts.py::test_cfp_form_mixin_update_cfp_texts_early_returns_and_updates`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
