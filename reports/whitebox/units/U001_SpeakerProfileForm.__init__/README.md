# U001 · `SpeakerProfileForm.__init__`

**Đã phủ đủ C2: 30/30 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/interfaces/forms/profile.py`](../../../../src/pretalx/person/interfaces/forms/profile.py) dòng 31–150 |
| Độ phức tạp Radon (CC) | 38 |
| CFG | N = 31 nút, E = 45 cạnh |
| V(G) = số quyết định + 1 | 15 + 1 = 16 (= E − N + 2 = 45 − 31 + 2) |
| Nhánh C2 | 30/30 |
| Số test case | 5 |
| File test | [`test_U001_SpeakerProfileForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 31      def __init__(
 32          self,
 33          *args,
 34          event,
 35          name=None,
 36          with_email=True,
 37          essential_only=False,
 38          is_orga=False,
 39          **kwargs,
 40      ):
 41          self.event = event
 42          self.essential_only = essential_only
 43          self.is_orga = is_orga
 44          instance = kwargs.get("instance")
 45          self.user = instance.user if instance else None
 46          self._show_email = with_email and instance is not None and not essential_only
 47          self._show_locale = (
 48              is_orga
 49              and not essential_only
 50              and instance is not None
 51              and len(event.named_locales) > 1
 52          )
 53  
 54          super().__init__(*args, **kwargs)
 55  
 56          if self.event and "availabilities" in self.fields:
 57              self.fields["availabilities"].event = self.event
 58              self.fields["availabilities"].instance = self.instance
 59              self.fields["availabilities"].set_initial_from_instance()
 60              self.initial["availabilities"] = self.fields["availabilities"].initial
 61  
 62          if self.instance and self.instance.name:
 63              name_initial = self.instance.name
 64          else:
 65              name_initial = name or (self.user.name if self.user else None)
 66          name_field = User._meta.get_field("name")
 67          self.fields["name"] = name_field.formfield(
 68              initial=name_initial,
 69              disabled=self.read_only,
 70              help_text=name_field.help_text,
 71          )
 72          self._update_cfp_texts("name")
 73  
 74          if self._show_email:
 75              email_field = self.fields["email"]
 76              account_email = self.user.email if self.user else None
 77              if account_email:
 78                  email_field.widget.attrs.setdefault("placeholder", account_email)
 79                  if not email_field.help_text:
 80                      email_field.help_text = _(
 81                          "Leave empty to use the account email address ({email})."
 82                      ).format(email=account_email)
 83          else:
 84              self.fields.pop("email", None)
 85  
 86          if self._show_locale:
 87              locale_field = self.fields["locale"]
 88              locale_names = dict(self.event.named_locales)
 89              fallback = self.user.locale if self.user else None
 90              if fallback not in self.event.locales:
 91                  fallback = self.event.locale
 92              locale_field.choices = [
 93                  (
 94                      "",
 95                      _("Automatic ({locale})").format(
 96                          locale=locale_names.get(fallback, fallback)
 97                      ),
 98                  ),
 99                  *self.event.named_locales,
100              ]
101          else:
102              self.fields.pop("locale", None)
103  
104          if "avatar" in self.fields:
105              current_picture = (
106                  self.instance.profile_picture
107                  if self.instance and not self.instance._state.adding
108                  else None
109              )
110              self.fields["avatar"].user = self.user
111              self.fields["avatar"].current_picture = current_picture
112              self.fields["avatar"].upload_only = self.is_orga
113              self.fields["avatar"].set_widget_data()
114  
115          if self.field_configuration:
116              field_order = [
117                  field_data["key"] for field_data in self.field_configuration.values()
118              ]
119              self._reorder_fields(field_order)
120          else:
121              for field_name, field in self.fields.items():
122                  if label := cfp_field_label(self.event, field_name):
123                      field.label = label
124  
125          if (
126              "biography" in self.fields
127              and self.user
128              and not self.is_orga
129              and not self.read_only
130              and not getattr(self.instance, "biography", None)
131          ):
132              suggestions = list(
133                  other_speaker_profiles(self.instance)
134                  .filter(biography__gt="")
135                  .values_list("pk", "event__name", "biography")
136              )
137              if suggestions:
138                  self.fields["biography"].widget = BiographyWidget(
139                      suggestions=[
140                          {"id": pk, "event_name": event_name, "biography": bio}
141                          for pk, event_name, bio in suggestions
142                      ]
143                  )
144  
145          if not self.is_orga:
146              self.fields.pop("internal_notes", None)
147  
148          if self.is_bound and not self.is_valid() and "availabilities" in self.errors:
149              self.data = self.data.copy()
150              self.data["availabilities"] = self.initial["availabilities"]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L41–56: if self.event and 'availabilities' in self.fields"}
  B2["L57–60: self.fields[#quot;availabilit… … self.initial[#quot;availabili…"]
  B3{"L62: if self.instance and self.instance.name"}
  B4["L63: name_initial = self.instance.name"]
  B5["L65: name_initial = name or (self.user.name if self.user else No…"]
  B6{"L66–74: if self._show_email"}
  B7{"L75–77: if account_email"}
  B8{"L78–79: if not email_field.help_text"}
  B9["L80: email_field.help_text = _("]
  B10["L84: self.fields.pop(#quot;email#quot;, None)"]
  B11{"L86: if self._show_locale"}
  B12{"L87–90: if fallback not in self.event.locales"}
  B13["L91: fallback = self.event.locale"]
  B14["L92: locale_field.choices = ["]
  B15["L102: self.fields.pop(#quot;locale#quot;, None)"]
  B16{"L104: if 'avatar' in self.fields"}
  B17["L105–113: current_picture = ( … self.fields[#quot;avatar#quot…"]
  B18{"L115: if self.field_configuration"}
  B19["L116–119: field_order = [ … self._reorder_fields(field_or…"]
  B20{"L121: for (field_name, field) in self.fields.items()"}
  B21{"L122: if (label := cfp_field_label(self.event, field_name))"}
  B22["L123: field.label = label"]
  B23{"L125: if 'biography' in self.fields and self.user and (not self.i…"}
  B24{"L132–137: if suggestions"}
  B25["L138: self.fields[#quot;biography#quot;].widget = BiographyWidget("]
  B26{"L145: if not self.is_orga"}
  B27["L146: self.fields.pop(#quot;internal_notes#quot;, None)"]
  B28{"L148: if self.is_bound and (not self.is_valid()) and ('availabili…"}
  B29["L149–150: self.data = self.data.copy() … self.data[#quot;availabilitie…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B10
  B7 -- Đúng --> B8
  B7 -- Sai --> B11
  B8 -- Đúng --> B9
  B8 -- Sai --> B11
  B9 --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B15
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 --> B16
  B15 --> B16
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> B18
  B18 -- Đúng --> B19
  B18 -- Sai --> B20
  B19 --> B23
  B20 -- lặp --> B21
  B20 -- thoát vòng lặp --> B23
  B21 -- Sai --> B20
  B21 -- Đúng --> B22
  B22 --> B20
  B23 -- Đúng --> B24
  B23 -- Sai --> B26
  B24 -- Đúng --> B25
  B24 -- Sai --> B26
  B25 --> B26
  B26 -- Đúng --> B27
  B26 -- Sai --> B28
  B27 --> B28
  B28 -- Đúng --> B29
  B28 -- Sai --> EXIT
  B29 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L56→L57 (Đúng) | U001-WB-03, U001-WB-02, U001-WB-05, U001-WB-01 |
| 2 | L56→L62 (Sai) | U001-WB-04 |
| 3 | L62→L63 (Đúng) | U001-WB-02 |
| 4 | L62→L65 (Sai) | U001-WB-03, U001-WB-04, U001-WB-05, U001-WB-01 |
| 5 | L74→L75 (Đúng) | U001-WB-02, U001-WB-01 |
| 6 | L74→L84 (Sai) | U001-WB-03, U001-WB-04, U001-WB-05, U001-WB-01 |
| 7 | L77→L78 (Đúng) | U001-WB-02, U001-WB-01 |
| 8 | L77→L86 (Sai) | U001-WB-01 |
| 9 | L79→L80 (Đúng) | U001-WB-02 |
| 10 | L79→L86 (Sai) | U001-WB-01 |
| 11 | L86→L102 (Sai) | U001-WB-03, U001-WB-04, U001-WB-05, U001-WB-01 |
| 12 | L86→L87 (Đúng) | U001-WB-02, U001-WB-01 |
| 13 | L90→L91 (Đúng) | U001-WB-02 |
| 14 | L90→L92 (Sai) | U001-WB-01 |
| 15 | L104→L105 (Đúng) | U001-WB-03, U001-WB-02, U001-WB-05, U001-WB-01 |
| 16 | L104→L115 (Sai) | U001-WB-04 |
| 17 | L115→L116 (Đúng) | U001-WB-02 |
| 18 | L115→L121 (Sai) | U001-WB-03, U001-WB-04, U001-WB-05, U001-WB-01 |
| 19 | L121→L122 (lặp) | U001-WB-03, U001-WB-04, U001-WB-05, U001-WB-01 |
| 20 | L121→L125 (thoát vòng lặp) | U001-WB-03, U001-WB-04, U001-WB-05, U001-WB-01 |
| 21 | L122→L121 (Sai) | U001-WB-03, U001-WB-04, U001-WB-05, U001-WB-01 |
| 22 | L122→L123 (Đúng) | U001-WB-03 |
| 23 | L125→L132 (Đúng) | U001-WB-03, U001-WB-01 |
| 24 | L125→L145 (Sai) | U001-WB-02, U001-WB-04, U001-WB-05, U001-WB-01 |
| 25 | L137→L138 (Đúng) | U001-WB-03 |
| 26 | L137→L145 (Sai) | U001-WB-01 |
| 27 | L145→L146 (Đúng) | U001-WB-03, U001-WB-04, U001-WB-05, U001-WB-01 |
| 28 | L145→L148 (Sai) | U001-WB-02, U001-WB-01 |
| 29 | L148→L149 (Đúng) | U001-WB-05 |
| 30 | L148→thoát hàm (Sai) | U001-WB-03, U001-WB-02, U001-WB-04, U001-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U001-WB-01 | Kịch bản dựng trong test: speaker profile form init orga locale fallback and empty suggestions | assert form.fields["email"].help_text == "Preset help"; assert "German" in str(form.fields["locale"].choices[0][1]); assert "placeholder" not in form_no_user.fields["email"].widget.attrs; … (+1 assert) | L56→L57 (Đúng); L62→L65 (Sai); L74→L75 (Đúng); L74→L84 (Sai); L77→L78 (Đúng); L77→L86 (Sai); L79→L86 (Sai); L86→L102 (Sai); L86→L87 (Đúng); L90→L92 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L132 (Đúng); L125→L145 (Sai); L137→L145 (Sai); L145→L146 (Đúng); L145→L148 (Sai); L148→thoát hàm (Sai) | Pass |
| U001-WB-02 | Kịch bản dựng trong test: speaker profile form init orga with locale email and field configuration | assert form.fields["name"].initial == "Profile Name"; assert form.fields["email"].widget.attrs["placeholder"] == "u@example.com"; assert "u@example.com" in str(form.fields["email"].help_text); … (+7 assert) | L56→L57 (Đúng); L62→L63 (Đúng); L74→L75 (Đúng); L77→L78 (Đúng); L79→L80 (Đúng); L86→L87 (Đúng); L90→L91 (Đúng); L104→L105 (Đúng); L115→L116 (Đúng); L125→L145 (Sai); L145→L148 (Sai); L148→thoát hàm (Sai) | Pass |
| U001-WB-03 | Kịch bản dựng trong test: speaker profile form init without email or locale and with suggestions | assert form.fields["name"].initial == "User Name"; assert "email" not in form.fields; assert "locale" not in form.fields; … (+4 assert) | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L122→L123 (Đúng); L125→L132 (Đúng); L137→L138 (Đúng); L145→L146 (Đúng); L148→thoát hàm (Sai) | Pass |
| U001-WB-04 | Kịch bản dựng trong test: speaker profile form init without instance or event and with existing email help | assert form.fields["name"].initial == "Fallback Name"; assert "availabilities" not in form.fields; assert "avatar" not in form.fields | L56→L62 (Sai); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L115 (Sai); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→thoát hàm (Sai) | Pass |
| U001-WB-05 | Kịch bản dựng trong test: speaker profile form init resets invalid availabilities on bound form | assert form.data["availabilities"] == "initial-avail" | L56→L57 (Đúng); L62→L65 (Sai); L74→L84 (Sai); L86→L102 (Sai); L104→L105 (Đúng); L115→L121 (Sai); L121→L122 (lặp); L121→L125 (thoát vòng lặp); L122→L121 (Sai); L125→L145 (Sai); L145→L146 (Đúng); L148→L149 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U001-WB-01: `Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_orga_locale_fallback_and_empty_suggestions`
- U001-WB-02: `Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_orga_with_locale_email_and_field_configuration`
- U001-WB-03: `Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_without_email_or_locale_and_with_suggestions`
- U001-WB-04: `Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_without_instance_or_event_and_with_existing_email_help`
- U001-WB-05: `Unit/bo_test_c2/test_U001_SpeakerProfileForm___init.py::test_speaker_profile_form_init_resets_invalid_availabilities_on_bound_form`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
