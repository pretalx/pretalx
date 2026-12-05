# U106 · `EventForm.__init__`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/interfaces/forms/event.py`](../../../../src/pretalx/event/interfaces/forms/event.py) dòng 191–248 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 2 |
| File test | [`test_event_forms_event_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_event_forms_event_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
191      def __init__(self, *args, **kwargs):
192          self.is_administrator = kwargs.pop("is_administrator", False)
193          super().__init__(*args, **kwargs)
194          site_url = f"<code>{settings.SITE_HOST}</code>"
195          self.fields["custom_domain"].help_text += ". " + _(
196              "Make sure to point a CNAME record from your domain to {site_url}."
197          ).format(site_url=site_url)
198          self.initial["locales"] = self.instance.locales
199          self.initial["content_locales"] = self.instance.content_locales
200          self.fields["show_featured"].help_text = (
201              str(self.fields["show_featured"].help_text)
202              + " "
203              + str(_("You can find the page <a {href}>here</a>.")).format(
204                  href=f'href="{self.instance.urls.featured}"'
205              )
206          )
207          if self.instance.get_feature_flag("show_featured") == "never":
208              del self.fields["featured_sessions_text"]
209          if self.instance.custom_domain:
210              self.fields["slug"].widget.addon_before = f"{self.instance.custom_domain}/"
211          if not self.is_administrator:
212              self.fields["slug"].disabled = True
213              self.fields["slug"].help_text = _(
214                  "Please contact your administrator if you need to change the short name of your event."
215              )
216          self.fields["date_to"].help_text = _(
217              "Any sessions you have scheduled already will be moved if you change the event dates. You will have to release a new schedule version to notify all speakers."
218          )
219          self.fields["locales"].choices = [
220              choice
221              for choice in settings.LANGUAGES
222              if settings.LANGUAGES_INFORMATION[choice[0]].get("visible", True)
223              or choice[0] in self.instance.plugin_locales
224          ]
225          self.fields["content_locales"].choices = self.instance.available_content_locales
226  
227          fonts = get_fonts(self.instance)
228          if fonts:
229              default = pgettext_lazy("default choice in a menu", "Default")
230              font_choices = [("", f"Titillium Web ({default})")]
231              font_choices += sorted([(name, name) for name in fonts], key=lambda c: c[0])
232              text_font_choices = [("", f"Muli ({default})")]
233              text_font_choices += sorted(
234                  [(name, name) for name in fonts], key=lambda c: c[0]
235              )
236              self.fields["heading_font"].choices = font_choices
237              self.fields["heading_font"].widget = FontSelect(
238                  fonts=fonts, choices=font_choices, default_font="Titillium Web"
239              )
240              self.fields["text_font"].choices = text_font_choices
241              self.fields["text_font"].widget = FontSelect(
242                  fonts=fonts, choices=text_font_choices, default_font="Muli"
243              )
244          else:
245              del self.fields["heading_font"]
246              del self.fields["text_font"]
247  
248          self._init_attendee_signup_fields()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L192–207: if self.instance.get_feature_flag('show_featured') == 'neve…"}
  B2["L208: del self.fields[#quot;featured_sessions_text#quot;]"]
  B3{"L209: if self.instance.custom_domain"}
  B4["L210: self.fields[#quot;slug#quot;].widget.addon_before = f#quot;{self.instance.…"]
  B5{"L211: if not self.is_administrator"}
  B6["L212–213: self.fields[#quot;slug#quot;]… … self.fields[#quot;slug#quot;]…"]
  B7{"L216–228: if fonts"}
  B8["L229–241: default = pgettext_lazy(#quot… … self.fields[#quot;text_font#q…"]
  B9["L245–246: del self.fields[#quot;heading… … del self.fields[#quot;text_fo…"]
  B10["L248: self._init_attendee_signup_fields()"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L207→L208 (Đúng) | U106-WB-02 |
| 2 | L207→L209 (Sai) | U106-WB-01 |
| 3 | L209→L210 (Đúng) | U106-WB-01 |
| 4 | L209→L211 (Sai) | U106-WB-02 |
| 5 | L211→L212 (Đúng) | U106-WB-01 |
| 6 | L211→L216 (Sai) | U106-WB-02 |
| 7 | L228→L229 (Đúng) | U106-WB-01 |
| 8 | L228→L245 (Sai) | U106-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U106-WB-01 | Kịch bản dựng trong test: event form init with fonts tracks custom domain and non admin | assert "featured_sessions_text" in form.fields; assert form.fields["slug"].widget.addon_before == "https://conf.example.com/"; assert form.fields["slug"].disabled is True; … (+4 assert) | L207→L209 (Sai); L209→L210 (Đúng); L211→L212 (Đúng); L228→L229 (Đúng) | Pass |
| U106-WB-02 | Kịch bản dựng trong test: event form init without fonts tracks featured and as admin | assert "featured_sessions_text" not in form.fields; assert form.fields["slug"].disabled is False; assert "heading_font" not in form.fields; … (+2 assert) | L207→L208 (Đúng); L209→L211 (Sai); L211→L216 (Sai); L228→L245 (Sai) | Pass |

Test tương ứng (pytest node id):

- U106-WB-01: `Unit/whitebox/test_event_forms_event_units.py::test_event_form_init_with_fonts_tracks_custom_domain_and_non_admin`
- U106-WB-02: `Unit/whitebox/test_event_forms_event_units.py::test_event_form_init_without_fonts_tracks_featured_and_as_admin`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
