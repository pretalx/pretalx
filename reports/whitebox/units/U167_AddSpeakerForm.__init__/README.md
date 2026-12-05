# U167 · `AddSpeakerForm.__init__`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/forms/submission.py`](../../../../src/pretalx/orga/forms/submission.py) dòng 96–133 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 2 |
| File test | [`test_U167_AddSpeakerForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U167_AddSpeakerForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 96      def __init__(
 97          self,
 98          *args,
 99          event=None,
100          submission=None,
101          form_renderer=None,
102          standalone=False,
103          **kwargs,
104      ):
105          self.created_profile = False
106          super().__init__(*args, **kwargs)
107          self.event = event
108          self.submission = submission
109          self.standalone = standalone
110          self.fields["speaker"].widget.remote_url = event.orga_urls.speaker_search
111          if standalone:
112              self.fields["speaker"].widget.attrs["data-existing-selectable"] = "false"
113              self.fields["speaker"].widget.attrs["data-existing-note"] = _(
114                  "This speaker already exists."
115              )
116              self.fields["send_invite"].initial = True
117          if not event.named_locales or len(event.named_locales) < 2:
118              self.fields.pop("locale")
119          else:
120              self.fields["locale"].choices = event.named_locales
121              self.fields["locale"].initial = event.locale
122          self.invite_role = (
123              MailTemplateRoles.STANDALONE_SPEAKER_INVITE
124              if standalone
125              else MailTemplateRoles.NEW_SPEAKER_INVITE
126          )
127          self.invite_template = mail_template_by_role(event, self.invite_role)
128          if not self.is_bound:
129              initial = self.invite_template_variants.get(
130                  event.locale
131              ) or self._render_invite(event.locale)
132              self.fields["invite_subject"].initial = initial["subject"]
133              self.fields["invite_text"].initial = initial["text"]
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L105–111: if standalone"}
  B2["L112–116: self.fields[#quot;speaker#quo… … self.fields[#quot;send_invite…"]
  B3{"L117: if not event.named_locales or len(event.named_locales) #lt; 2"}
  B4["L118: self.fields.pop(#quot;locale#quot;)"]
  B5["L120–121: self.fields[#quot;locale#quot… … self.fields[#quot;locale#quot…"]
  B6{"L122–128: if not self.is_bound"}
  B7["L129–133: initial = self.invite_templat… … self.fields[#quot;invite_text…"]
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
  B6 -- Sai --> EXIT
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L111→L112 (Đúng) | U167-WB-02 |
| 2 | L111→L117 (Sai) | U167-WB-01 |
| 3 | L117→L118 (Đúng) | U167-WB-01 |
| 4 | L117→L120 (Sai) | U167-WB-02 |
| 5 | L128→L129 (Đúng) | U167-WB-02 |
| 6 | L128→thoát hàm (Sai) | U167-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U167-WB-01 | Kịch bản dựng trong test: add speaker form init bound skips invite initial | assert "locale" not in form.fields; assert form.fields["invite_subject"].initial is None | L111→L117 (Sai); L117→L118 (Đúng); L128→thoát hàm (Sai) | Pass |
| U167-WB-02 | Kịch bản dựng trong test: add speaker form init standalone multi locale renders missing variant | assert form.invite_role == submission_forms.MailTemplateRoles.STANDALONE_SPEAKER_INVITE; assert form.fields["speaker"].widget.attrs["data-existing-selectable"] == "false"; assert form.fields["send_invite"].initial is True; … (+4 assert) | L111→L112 (Đúng); L117→L120 (Sai); L128→L129 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U167-WB-01: `Unit/bo_test_c2/test_U167_AddSpeakerForm___init.py::test_add_speaker_form_init_bound_skips_invite_initial`
- U167-WB-02: `Unit/bo_test_c2/test_U167_AddSpeakerForm___init.py::test_add_speaker_form_init_standalone_multi_locale_renders_missing_variant`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
