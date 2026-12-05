# U109 · `_resolve_fonts`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/cards.py`](../../../../src/pretalx/submission/interfaces/cards.py) dòng 165–201 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 14 nút, E = 20 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 20 − 14 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 5 |
| File test | [`test_submission_cards_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_cards_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
165  def _resolve_fonts(event=None):
166      """Determine the reportlab font names to use for this event.
167  
168      Returns (heading_font_name, text_font_name, text_italic_font_name)
169      for use with reportlab ParagraphStyle fontName. Falls back to
170      built-in defaults when no event is given or no custom fonts are set.
171      """
172      heading_font_name = "Titillium-Bold"
173      text_font_name = "Muli"
174      text_italic_font_name = "Muli-Italic"
175  
176      if not event:
177          return heading_font_name, text_font_name, text_italic_font_name
178  
179      fonts = get_fonts(event)
180      heading_font_setting = event.display_settings.get("heading_font", "")
181      text_font_setting = event.display_settings.get("text_font", "")
182  
183      if heading_font_setting and heading_font_setting in fonts:
184          registered = _register_plugin_font(
185              heading_font_setting, fonts[heading_font_setting]
186          )
187          if "regular" in registered:
188              heading_font_name = heading_font_setting
189              if "bold" in registered:
190                  heading_font_name = heading_font_setting + "-Bold"
191  
192      if text_font_setting and text_font_setting in fonts:
193          registered = _register_plugin_font(text_font_setting, fonts[text_font_setting])
194          if "regular" in registered:
195              text_font_name = text_font_setting
196              if "italic" in registered:
197                  text_italic_font_name = text_font_setting + "-Italic"
198              else:
199                  text_italic_font_name = text_font_setting
200  
201      return heading_font_name, text_font_name, text_italic_font_name
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L172–176: if not event"}
  B2["L177: return heading_font_name, text_font_name, text_italic_font_…"]
  B3{"L179–183: if heading_font_setting and heading_font_setting in fonts"}
  B4{"L184–187: if 'regular' in registered"}
  B5{"L188–189: if 'bold' in registered"}
  B6["L190: heading_font_name = heading_font_setting + #quot;-Bold#quot;"]
  B7{"L192: if text_font_setting and text_font_setting in fonts"}
  B8{"L193–194: if 'regular' in registered"}
  B9{"L195–196: if 'italic' in registered"}
  B10["L197: text_italic_font_name = text_font_setting + #quot;-Italic#quot;"]
  B11["L199: text_italic_font_name = text_font_setting"]
  B12["L201: return heading_font_name, text_font_name, text_italic_font_…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B7
  B4 -- Đúng --> B5
  B4 -- Sai --> B7
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B12
  B8 -- Đúng --> B9
  B8 -- Sai --> B12
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B12
  B11 --> B12
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L176→L177 (Đúng) | U109-WB-05 |
| 2 | L176→L179 (Sai) | U109-WB-03, U109-WB-02, U109-WB-04, U109-WB-01 |
| 3 | L183→L184 (Đúng) | U109-WB-03, U109-WB-02, U109-WB-01 |
| 4 | L183→L192 (Sai) | U109-WB-04 |
| 5 | L187→L188 (Đúng) | U109-WB-02, U109-WB-01 |
| 6 | L187→L192 (Sai) | U109-WB-03 |
| 7 | L189→L190 (Đúng) | U109-WB-01 |
| 8 | L189→L192 (Sai) | U109-WB-02 |
| 9 | L192→L193 (Đúng) | U109-WB-03, U109-WB-02, U109-WB-01 |
| 10 | L192→L201 (Sai) | U109-WB-04 |
| 11 | L194→L195 (Đúng) | U109-WB-02, U109-WB-01 |
| 12 | L194→L201 (Sai) | U109-WB-03 |
| 13 | L196→L197 (Đúng) | U109-WB-01 |
| 14 | L196→L199 (Sai) | U109-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U109-WB-01 | variants_by_font={'Head': {'bold', 'regular'}, 'Body': {'italic', 'regular'}} | expected=('Head-Bold', 'Body', 'Body-Italic') ¦ assert cards._resolve_fonts(event) == expected | L176→L179 (Sai); L183→L184 (Đúng); L187→L188 (Đúng); L189→L190 (Đúng); L192→L193 (Đúng); L194→L195 (Đúng); L196→L197 (Đúng) | Pass |
| U109-WB-02 | variants_by_font={'Head': {'regular'}, 'Body': {'regular'}} | expected=('Head', 'Body', 'Body') ¦ assert cards._resolve_fonts(event) == expected | L176→L179 (Sai); L183→L184 (Đúng); L187→L188 (Đúng); L189→L192 (Sai); L192→L193 (Đúng); L194→L195 (Đúng); L196→L199 (Sai) | Pass |
| U109-WB-03 | Kịch bản dựng trong test: when plugin fonts lack regular variant | assert cards._resolve_fonts(event) == ("Titillium-Bold", "Muli", "Muli-Italic") | L176→L179 (Sai); L183→L184 (Đúng); L187→L192 (Sai); L192→L193 (Đúng); L194→L201 (Sai) | Pass |
| U109-WB-04 | Kịch bản dựng trong test: without matching settings returns defaults | assert cards._resolve_fonts(event) == ("Titillium-Bold", "Muli", "Muli-Italic") | L176→L179 (Sai); L183→L192 (Sai); L192→L201 (Sai) | Pass |
| U109-WB-05 | Kịch bản dựng trong test: without event returns defaults | assert cards._resolve_fonts(None) == ("Titillium-Bold", "Muli", "Muli-Italic") | L176→L177 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U109-WB-01: `Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_uses_registered_variants[variants_by_font0-expected0]`
- U109-WB-02: `Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_uses_registered_variants[variants_by_font1-expected1]`
- U109-WB-03: `Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_when_plugin_fonts_lack_regular_variant`
- U109-WB-04: `Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_without_matching_settings_returns_defaults`
- U109-WB-05: `Unit/whitebox/test_submission_cards_units.py::test_resolve_fonts_without_event_returns_defaults`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
