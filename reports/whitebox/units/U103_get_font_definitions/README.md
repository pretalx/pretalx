# U103 · `get_font_definitions`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/fonts.py`](../../../../src/pretalx/common/fonts.py) dòng 23–60 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 20 nút, E = 26 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 26 − 20 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 1 |
| File test | [`test_U103_get_font_definitions.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U103_get_font_definitions.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
23  def get_font_definitions(fonts, selected_fonts):
24      """Generate @font-face CSS rules for the given font families.
25  
26      Args:
27          fonts: dict from get_fonts() — all available fonts
28          selected_fonts: iterable of font family names to generate rules for
29      Returns:
30          str of @font-face CSS rules
31      """
32      rules = []
33      for font_name in selected_fonts:
34          if font_name not in fonts:
35              continue
36          font = fonts[font_name]
37          for variant, formats in font.items():
38              if not isinstance(formats, dict):
39                  continue
40              srcs = [
41                  f"url('{static(formats[fmt])}') format('{fmt}')"
42                  for fmt in ("woff2", "woff", "truetype")
43                  if fmt in formats
44              ]
45              if not srcs:
46                  continue
47              rules.append("@font-face {")
48              rules.append(f'  font-family: "{font_name}";')
49              if variant in ("italic", "bolditalic"):
50                  rules.append("  font-style: italic;")
51              else:
52                  rules.append("  font-style: normal;")
53              if variant in ("bold", "bolditalic"):
54                  rules.append("  font-weight: bold;")
55              else:
56                  rules.append("  font-weight: normal;")
57              rules.append(f"  src: {', '.join(srcs)};")
58              rules.append("  font-display: swap;")
59              rules.append("}")
60      return "\n".join(rules)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L32: rules = []"]
  B2{"L33: for font_name in selected_fonts"}
  B3{"L34: if font_name not in fonts"}
  B4["L35: continue"]
  B5["L36: font = fonts[font_name]"]
  B6{"L37: for (variant, formats) in font.items()"}
  B7{"L38: if not isinstance(formats, dict)"}
  B8["L39: continue"]
  B9{"L40–45: if not srcs"}
  B10["L46: continue"]
  B11{"L47–49: if variant in ('italic', 'bolditalic')"}
  B12["L50: rules.append(#quot; font-style: italic;#quot;)"]
  B13["L52: rules.append(#quot; font-style: normal;#quot;)"]
  B14{"L53: if variant in ('bold', 'bolditalic')"}
  B15["L54: rules.append(#quot; font-weight: bold;#quot;)"]
  B16["L56: rules.append(#quot; font-weight: normal;#quot;)"]
  B17["L57–59: rules.append(f#quot; src: {',… … rules.append(#quot;}#quot;)"]
  B18["L60: return #quot;\n#quot;.join(rules)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B18
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 --> B6
  B6 -- thoát vòng lặp --> B2
  B6 -- lặp --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B6
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B6
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B14
  B13 --> B14
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B17
  B16 --> B17
  B17 --> B6
  B18 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L33→L34 (lặp) | U103-WB-01 |
| 2 | L33→L60 (thoát vòng lặp) | U103-WB-01 |
| 3 | L34→L35 (Đúng) | U103-WB-01 |
| 4 | L34→L36 (Sai) | U103-WB-01 |
| 5 | L37→L33 (thoát vòng lặp) | U103-WB-01 |
| 6 | L37→L38 (lặp) | U103-WB-01 |
| 7 | L38→L39 (Đúng) | U103-WB-01 |
| 8 | L38→L40 (Sai) | U103-WB-01 |
| 9 | L45→L46 (Đúng) | U103-WB-01 |
| 10 | L45→L47 (Sai) | U103-WB-01 |
| 11 | L49→L50 (Đúng) | U103-WB-01 |
| 12 | L49→L52 (Sai) | U103-WB-01 |
| 13 | L53→L54 (Đúng) | U103-WB-01 |
| 14 | L53→L56 (Sai) | U103-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U103-WB-01 | Kịch bản dựng trong test: handles variants formats and skips | assert 'font-family: "CustomSans";' in css; assert "url('/static/fonts/reg.woff2') format('woff2')" in css; assert "url('/static/fonts/reg.woff') format('woff')" in css; … (+5 assert) | L33→L34 (lặp); L33→L60 (thoát vòng lặp); L34→L35 (Đúng); L34→L36 (Sai); L37→L33 (thoát vòng lặp); L37→L38 (lặp); L38→L39 (Đúng); L38→L40 (Sai); L45→L46 (Đúng); L45→L47 (Sai); L49→L50 (Đúng); L49→L52 (Sai); L53→L54 (Đúng); L53→L56 (Sai) | Pass |

Test tương ứng (pytest node id):

- U103-WB-01: `Unit/bo_test_c2/test_U103_get_font_definitions.py::test_get_font_definitions_handles_variants_formats_and_skips`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
