# U131 · `parse_attributes`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/components.py`](../../../../src/pretalx/common/components.py) dòng 91–113 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 4 |
| File test | [`test_common_components_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_components_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 91  def parse_attributes(parser, token, props, slots=()):
 92      bits = token.split_contents()
 93      tag_name = bits[0]
 94      attributes = {}
 95      for bit in bits[1:]:
 96          name, separator, value = bit.partition("=")
 97          if not separator or not value:
 98              raise TemplateSyntaxError(
 99                  f"{{% {tag_name} %}} takes attribute=value pairs, but got {bit!r}."
100              )
101          if name not in props:
102              accepted = ", ".join(sorted(props)) or "none"
103              known_slots = f" Slots: {', '.join(sorted(slots))}." if slots else ""
104              raise TemplateSyntaxError(
105                  f"{{% {tag_name} %}} got an unknown attribute {name!r}. "
106                  f"Accepted attributes: {accepted}.{known_slots}"
107              )
108          if name in attributes:
109              raise TemplateSyntaxError(
110                  f"{{% {tag_name} %}} got the attribute {name!r} twice."
111              )
112          attributes[name] = parser.compile_filter(value)
113      return attributes
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L92–94: bits = token.split_contents() … attributes = {}"]
  B2{"L95: for bit in bits[1:]"}
  B3{"L96–97: if not separator or not value"}
  B4["L98: raise TemplateSyntaxError("]
  B5{"L101: if name not in props"}
  B6["L102–104: accepted = #quot;, #quot;.joi… … raise TemplateSyntaxError("]
  B7{"L108: if name in attributes"}
  B8["L109: raise TemplateSyntaxError("]
  B9["L112: attributes[name] = parser.compile_filter(value)"]
  B10["L113: return attributes"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B10
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 --> B2
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L95→L113 (thoát vòng lặp) | U131-WB-01 |
| 2 | L95→L96 (lặp) | U131-WB-02, U131-WB-03, U131-WB-01, U131-WB-04 |
| 3 | L97→L101 (Sai) | U131-WB-02, U131-WB-01, U131-WB-04 |
| 4 | L97→L98 (Đúng) | U131-WB-03 |
| 5 | L101→L102 (Đúng) | U131-WB-04 |
| 6 | L101→L108 (Sai) | U131-WB-02, U131-WB-01 |
| 7 | L108→L109 (Đúng) | U131-WB-02 |
| 8 | L108→L112 (Sai) | U131-WB-02, U131-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U131-WB-01 | Kịch bản dựng trong test: empty and valid pairs | assert parse_attributes(_parser(), _token("card"), props={"title"}) == {}; assert attrs == {"title": "FILTER('Hello')", "count": "FILTER(3)"} | L95→L113 (thoát vòng lặp); L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L112 (Sai) | Pass |
| U131-WB-02 | Kịch bản dựng trong test: rejects duplicate attribute | ném TemplateSyntaxError | L95→L96 (lặp); L97→L101 (Sai); L101→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai) | Pass |
| U131-WB-03 | raw_token='card title=' | ném TemplateSyntaxError | L95→L96 (lặp); L97→L98 (Đúng) | Pass |
| U131-WB-04 | Kịch bản dựng trong test: rejects unknown attribute with and without slots | ném TemplateSyntaxError | L95→L96 (lặp); L97→L101 (Sai); L101→L102 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U131-WB-01: `Unit/whitebox/test_common_components_units.py::test_parse_attributes_empty_and_valid_pairs`
- U131-WB-02: `Unit/whitebox/test_common_components_units.py::test_parse_attributes_rejects_duplicate_attribute`
- U131-WB-03: `Unit/whitebox/test_common_components_units.py::test_parse_attributes_rejects_malformed_pair[card title=]`
- U131-WB-04: `Unit/whitebox/test_common_components_units.py::test_parse_attributes_rejects_unknown_attribute_with_and_without_slots`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
