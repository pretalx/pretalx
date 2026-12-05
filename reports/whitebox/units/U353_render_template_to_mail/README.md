# U353 · `render_template_to_mail`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/render.py`](../../../../src/pretalx/mail/domain/render.py) dòng 119–148 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U353_render_template_to_mail.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U353_render_template_to_mail.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
119  def render_template_to_mail(
120      template, *, locale=None, safe_extra_context=None, context_kwargs=None
121  ):
122      """The canonical, safe way to construct QueuedMail objects from a
123      persisted :class:`MailTemplate`. Returns an unsaved
124      :class:`QueuedMail` with ``to`` / ``to_speakers`` unset; the caller picks
125      :func:`~pretalx.mail.domain.queue.save_draft`,
126      :func:`~pretalx.mail.domain.send.send_draft`, or
127      :func:`~pretalx.mail.domain.send.send_transient` next.
128  
129      For ad-hoc content not backed by a saved template (system mails,
130      on-the-fly invitations), use :func:`render_to_mail` directly.
131      """
132      if template._state.adding:
133          raise ValueError(
134              "render_template_to_mail requires a saved MailTemplate; "
135              "use render_to_mail for ad-hoc subject/text strings."
136          )
137      mail = render_to_mail(
138          subject_template=template.subject,
139          text_template=template.text,
140          event=template.event,
141          locale=locale,
142          safe_extra_context=safe_extra_context,
143          context_kwargs=context_kwargs,
144      )
145      mail.template = template
146      mail.reply_to = template.reply_to
147      mail.bcc = template.bcc
148      return mail
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L132: if template._state.adding"}
  B2["L133: raise ValueError("]
  B3["L137–148: mail = render_to_mail( … return mail"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L132→L133 (Đúng) | U353-WB-02 |
| 2 | L132→L137 (Sai) | U353-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U353-WB-01 | Kịch bản dựng trong test: delegates and copies envelope | assert result is fake_mail; assert captured == { "subject_template": "Subj", "text_template": "Body", "event": template.event, "locale": "de", "safe_extra_context": {"a": 1}, "context_kwargs": {"user": "u"}, }; assert fake_mail.template is template; … (+2 assert) | L132→L137 (Sai) | Pass |
| U353-WB-02 | Kịch bản dựng trong test: rejects unsaved template | ném ValueError | L132→L133 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U353-WB-01: `Unit/bo_test_c2/test_U353_render_template_to_mail.py::test_render_template_to_mail_delegates_and_copies_envelope`
- U353-WB-02: `Unit/bo_test_c2/test_U353_render_template_to_mail.py::test_render_template_to_mail_rejects_unsaved_template`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
