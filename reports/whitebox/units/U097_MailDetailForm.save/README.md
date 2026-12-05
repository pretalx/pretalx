# U097 · `MailDetailForm.save`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/interfaces/forms/queued_mail.py`](../../../../src/pretalx/mail/interfaces/forms/queued_mail.py) dòng 48–76 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 2 |
| File test | [`test_mail_forms_queued_mail_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_mail_forms_queued_mail_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
48      def save(self, *args, **kwargs):
49          # The organiser has eyes on the plain-text body now; any cached
50          # HTML rendering is stale. Drop it so delivery_html() falls back
51          # to regenerating from the edited text at send time. This removes
52          # some escaping, as we now have to assume that all content in
53          # the text is meant to be parsed as Markdown and is trusted, as
54          # it has been reviewed and modified by an organiser.
55          if self.has_changed() and "text" in self.changed_data:
56              self.instance.text_html = None
57          obj = super().save(*args, **kwargs)
58          if self.has_changed() and "to" in self.changed_data:
59              addresses = list(
60                  {
61                      address.strip().lower()
62                      for address in (obj.to or "").split(",")
63                      if address.strip()
64                  }
65              )
66              found_addresses = []
67              for address in addresses:
68                  speaker = speaker_by_email(obj.event, address)
69                  if speaker:
70                      obj.to_speakers.add(speaker)
71                      found_addresses.append(address)
72              addresses = set(addresses) - set(found_addresses)
73              addresses = ",".join(addresses) if addresses else ""
74              obj.to = addresses
75              obj.save()
76          return obj
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L55: if self.has_changed() and 'text' in self.changed_data"}
  B2["L56: self.instance.text_html = None"]
  B3{"L57–58: if self.has_changed() and 'to' in self.changed_data"}
  B4["L59–66: addresses = list( … found_addresses = []"]
  B5{"L67: for address in addresses"}
  B6{"L68–69: if speaker"}
  B7["L70–71: obj.to_speakers.add(speaker) … found_addresses.append(addres…"]
  B8["L72–75: addresses = set(addresses) - … … obj.save()"]
  B9["L76: return obj"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B9
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B8
  B6 -- Sai --> B5
  B6 -- Đúng --> B7
  B7 --> B5
  B8 --> B9
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L55→L56 (Đúng) | U097-WB-01 |
| 2 | L55→L57 (Sai) | U097-WB-02 |
| 3 | L58→L59 (Đúng) | U097-WB-01 |
| 4 | L58→L76 (Sai) | U097-WB-02 |
| 5 | L67→L68 (lặp) | U097-WB-01 |
| 6 | L67→L72 (thoát vòng lặp) | U097-WB-01 |
| 7 | L69→L67 (Sai) | U097-WB-01 |
| 8 | L69→L70 (Đúng) | U097-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U097-WB-01 | Kịch bản dựng trong test: mail detail form save clears text html and resolves some speakers | assert result is obj; assert form.instance.text_html is None; assert obj.to_speakers.added == [alice]; … (+2 assert) | L55→L56 (Đúng); L58→L59 (Đúng); L67→L68 (lặp); L67→L72 (thoát vòng lặp); L69→L67 (Sai); L69→L70 (Đúng) | Pass |
| U097-WB-02 | Kịch bản dựng trong test: mail detail form save unchanged keeps html and skips speaker lookup | assert result is obj; assert form.instance.text_html == "<p>cached</p>"; assert obj.to_speakers.added == []; … (+1 assert) | L55→L57 (Sai); L58→L76 (Sai) | Pass |

Test tương ứng (pytest node id):

- U097-WB-01: `Unit/whitebox/test_mail_forms_queued_mail_units.py::test_mail_detail_form_save_clears_text_html_and_resolves_some_speakers`
- U097-WB-02: `Unit/whitebox/test_mail_forms_queued_mail_units.py::test_mail_detail_form_save_unchanged_keeps_html_and_skips_speaker_lookup`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
