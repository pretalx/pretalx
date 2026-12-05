# U187 · `validate_key`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/text/css.py`](../../../../src/pretalx/common/text/css.py) dòng 112–130 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 9 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 12 − 9 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 4 |
| File test | [`test_common_text_css_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_text_css_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
112  def validate_key(*, key, style):
113      if key in acceptable_css_properties:
114          return
115      if key.split("-")[0] in ("background", "border", "margin", "padding"):
116          for value in style[key].split(" "):
117              if value not in acceptable_css_keywords and not valid_css_values.match(
118                  value
119              ):
120                  raise ValidationError(
121                      _("“{value}” is not allowed as attribute of “{key}”").format(
122                          key=key, value=value
123                      )
124                  )
125      else:
126          raise ValidationError(
127              _("You are not allowed to include “{key}” keys in your CSS.").format(
128                  key=key
129              )
130          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L113: if key in acceptable_css_properties"}
  B2["L114: return"]
  B3{"L115: if key.split('-')[0] in ('background', 'border', 'margin', …"}
  B4{"L116: for value in style[key].split(' ')"}
  B5{"L117: if value not in acceptable_css_keywords and (not valid_css_…"}
  B6["L120: raise ValidationError("]
  B7["L126: raise ValidationError("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B7
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> EXIT
  B5 -- Sai --> B4
  B5 -- Đúng --> B6
  B6 --> EXIT
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L113→L114 (Đúng) | U187-WB-02 |
| 2 | L113→L115 (Sai) | U187-WB-01, U187-WB-03, U187-WB-04 |
| 3 | L115→L116 (Đúng) | U187-WB-01, U187-WB-03 |
| 4 | L115→L126 (Sai) | U187-WB-04 |
| 5 | L116→L117 (lặp) | U187-WB-01, U187-WB-03 |
| 6 | L116→thoát hàm (thoát vòng lặp) | U187-WB-01 |
| 7 | L117→L116 (Sai) | U187-WB-01 |
| 8 | L117→L120 (Đúng) | U187-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U187-WB-01 | key='border-top'; value='1px solid black' | assert validate_key(key=key, style={key: value}) is None | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L116→thoát hàm (thoát vòng lặp); L117→L116 (Sai) | Pass |
| U187-WB-02 | Kịch bản dựng trong test: allows acceptable css property | assert validate_key(key="color", style={"color": "red"}) is None | L113→L114 (Đúng) | Pass |
| U187-WB-03 | Kịch bản dựng trong test: rejects disallowed attribute in prefixed property | assert "expression(1)" in str(exc_info.value); assert "border-radius" in str(exc_info.value); ném ValidationError | L113→L115 (Sai); L115→L116 (Đúng); L116→L117 (lặp); L117→L120 (Đúng) | Pass |
| U187-WB-04 | Kịch bản dựng trong test: rejects disallowed css property | assert "position" in str(exc_info.value); ném ValidationError | L113→L115 (Sai); L115→L126 (Sai) | Pass |

Test tương ứng (pytest node id):

- U187-WB-01: `Unit/whitebox/test_common_text_css_units.py::test_validate_key_allows_valid_prefixed_property_values[border-top-1px solid black]`
- U187-WB-02: `Unit/whitebox/test_common_text_css_units.py::test_validate_key_allows_acceptable_css_property`
- U187-WB-03: `Unit/whitebox/test_common_text_css_units.py::test_validate_key_rejects_disallowed_attribute_in_prefixed_property`
- U187-WB-04: `Unit/whitebox/test_common_text_css_units.py::test_validate_key_rejects_disallowed_css_property`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
