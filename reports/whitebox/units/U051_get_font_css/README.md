# U051 · `get_font_css`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/fonts.py`](../../../../src/pretalx/common/fonts.py) dòng 63–101 |
| Độ phức tạp Radon (CC) | 14 |
| CFG | N = 19 nút, E = 26 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (= E − N + 2 = 26 − 19 + 2) |
| Nhánh C2 | 16/16 |
| Số test case | 4 |
| File test | [`test_U051_get_font_css.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U051_get_font_css.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 63  def get_font_css(event):
 64      """Generate CSS for event-selected custom fonts.
 65  
 66      Returns @font-face rules and CSS variable overrides, or empty string
 67      if no custom fonts are selected.
 68      """
 69      heading_font = event.display_settings.get("heading_font", "")
 70      text_font = event.display_settings.get("text_font", "")
 71  
 72      if not heading_font and not text_font:
 73          return ""
 74  
 75      fonts = get_fonts(event)
 76      if not fonts:
 77          return ""
 78  
 79      selected = set()
 80      if heading_font and heading_font in fonts:
 81          selected.add(heading_font)
 82      if text_font and text_font in fonts:
 83          selected.add(text_font)
 84  
 85      if not selected:
 86          return ""
 87  
 88      parts = []
 89      font_face_css = get_font_definitions(fonts, selected)
 90      if font_face_css:
 91          parts.append(font_face_css)
 92  
 93      fallback = "var(--font-fallback)"
 94      variables = []
 95      if heading_font and heading_font in fonts:
 96          variables.append(f'  --font-family-title: "{heading_font}", {fallback};')
 97      if text_font and text_font in fonts:
 98          variables.append(f'  --font-family: "{text_font}", {fallback};')
 99      parts.append(":root {\n" + "\n".join(variables) + "\n}")
100  
101      return "\n".join(parts)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L69–72: if not heading_font and (not text_font)"}
  B2["L73: return #quot;#quot;"]
  B3{"L75–76: if not fonts"}
  B4["L77: return #quot;#quot;"]
  B5{"L79–80: if heading_font and heading_font in fonts"}
  B6["L81: selected.add(heading_font)"]
  B7{"L82: if text_font and text_font in fonts"}
  B8["L83: selected.add(text_font)"]
  B9{"L85: if not selected"}
  B10["L86: return #quot;#quot;"]
  B11{"L88–90: if font_face_css"}
  B12["L91: parts.append(font_face_css)"]
  B13{"L93–95: if heading_font and heading_font in fonts"}
  B14["L96: variables.append(f' --font-family-title: #quot;{heading_font}#quot;, …"]
  B15{"L97: if text_font and text_font in fonts"}
  B16["L98: variables.append(f' --font-family: #quot;{text_font}#quot;, {fallback…"]
  B17["L99–101: parts.append(#quot;:root {\n#… … return #quot;\n#quot;.join(pa…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> EXIT
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B15
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B17
  B17 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L72→L73 (Đúng) | U051-WB-04 |
| 2 | L72→L75 (Sai) | U051-WB-03, U051-WB-02, U051-WB-01 |
| 3 | L76→L77 (Đúng) | U051-WB-03 |
| 4 | L76→L79 (Sai) | U051-WB-03, U051-WB-02, U051-WB-01 |
| 5 | L80→L81 (Đúng) | U051-WB-02, U051-WB-01 |
| 6 | L80→L82 (Sai) | U051-WB-03, U051-WB-01 |
| 7 | L82→L83 (Đúng) | U051-WB-01 |
| 8 | L82→L85 (Sai) | U051-WB-03, U051-WB-02 |
| 9 | L85→L86 (Đúng) | U051-WB-03 |
| 10 | L85→L88 (Sai) | U051-WB-02, U051-WB-01 |
| 11 | L90→L91 (Đúng) | U051-WB-01 |
| 12 | L90→L93 (Sai) | U051-WB-02 |
| 13 | L95→L96 (Đúng) | U051-WB-02, U051-WB-01 |
| 14 | L95→L97 (Sai) | U051-WB-01 |
| 15 | L97→L98 (Đúng) | U051-WB-01 |
| 16 | L97→L99 (Sai) | U051-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U051-WB-01 | Kịch bản dựng trong test: text and both fonts with font face | assert "@font-face" in text_only_css; assert '--font-family: "BodyFont", var(--font-fallback);' in text_only_css; assert "--font-family-title:" not in text_only_css; … (+2 assert) | L72→L75 (Sai); L76→L79 (Sai); L80→L81 (Đúng); L80→L82 (Sai); L82→L83 (Đúng); L85→L88 (Sai); L90→L91 (Đúng); L95→L96 (Đúng); L95→L97 (Sai); L97→L98 (Đúng) | Pass |
| U051-WB-02 | Kịch bản dựng trong test: heading only without font face | assert "@font-face" not in css; assert '--font-family-title: "HeadFont", var(--font-fallback);' in css; assert "--font-family:" not in css | L72→L75 (Sai); L76→L79 (Sai); L80→L81 (Đúng); L82→L85 (Sai); L85→L88 (Sai); L90→L93 (Sai); L95→L96 (Đúng); L97→L99 (Sai) | Pass |
| U051-WB-03 | Kịch bản dựng trong test: returns empty when no registered or matching fonts | assert fonts_module.get_font_css(event) == "" | L72→L75 (Sai); L76→L77 (Đúng); L76→L79 (Sai); L80→L82 (Sai); L82→L85 (Sai); L85→L86 (Đúng) | Pass |
| U051-WB-04 | Kịch bản dựng trong test: returns empty when no fonts configured | assert fonts_module.get_font_css(event) == ""; assert called == [] | L72→L73 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U051-WB-01: `Unit/bo_test_c2/test_U051_get_font_css.py::test_get_font_css_text_and_both_fonts_with_font_face`
- U051-WB-02: `Unit/bo_test_c2/test_U051_get_font_css.py::test_get_font_css_heading_only_without_font_face`
- U051-WB-03: `Unit/bo_test_c2/test_U051_get_font_css.py::test_get_font_css_returns_empty_when_no_registered_or_matching_fonts`
- U051-WB-04: `Unit/bo_test_c2/test_U051_get_font_css.py::test_get_font_css_returns_empty_when_no_fonts_configured`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
