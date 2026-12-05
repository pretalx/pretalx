# U178 · `InfoForm.clean_additional_speaker`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/submission.py`](../../../../src/pretalx/submission/interfaces/forms/submission.py) dòng 284–308 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U178_InfoForm_clean_additional_speaker.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U178_InfoForm_clean_additional_speaker.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
284      def clean_additional_speaker(self):
285          emails = self.cleaned_data.get("additional_speaker", [])
286          if not emails:
287              return emails
288          if not self.instance._state.adding:
289              # An email already pending must not be counted again as a new
290              # invitation when the user re-submits a draft whose form still
291              # carries the address.
292              already_invited = {
293                  e.lower()
294                  for e in self.instance.invitations.values_list("email", flat=True)
295              }
296              new_count = sum(1 for e in emails if e.lower() not in already_invited)
297              current = self.instance.speakers.count()
298              pending = self.instance.invitations.count()
299          else:
300              # An unsaved proposal has the submitter as its first speaker.
301              new_count = len(emails)
302              current = 1
303              pending = 0
304          if new_count:
305              validate_speakers_within_limit(
306                  self.event, current=current, pending=pending, additional=new_count
307              )
308          return emails
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L285–286: if not emails"}
  B2["L287: return emails"]
  B3{"L288: if not self.instance._state.adding"}
  B4["L292–298: already_invited = { … pending = self.instance.invit…"]
  B5["L301–303: new_count = len(emails) … pending = 0"]
  B6{"L304: if new_count"}
  B7["L305: validate_speakers_within_limit("]
  B8["L308: return emails"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B6
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L286→L287 (Đúng) | U178-WB-01 |
| 2 | L286→L288 (Sai) | U178-WB-01 |
| 3 | L288→L292 (Đúng) | U178-WB-01 |
| 4 | L288→L301 (Sai) | U178-WB-01 |
| 5 | L304→L305 (Đúng) | U178-WB-01 |
| 6 | L304→L308 (Sai) | U178-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U178-WB-01 | Kịch bản dựng trong test: info form clean additional speaker branches | assert form.clean_additional_speaker() == []; assert limit_calls == []; assert form.clean_additional_speaker() == ["a@example.com", "b@example.com"]; … (+4 assert) | L286→L287 (Đúng); L286→L288 (Sai); L288→L292 (Đúng); L288→L301 (Sai); L304→L305 (Đúng); L304→L308 (Sai) | Pass |

Test tương ứng (pytest node id):

- U178-WB-01: `Unit/bo_test_c2/test_U178_InfoForm_clean_additional_speaker.py::test_info_form_clean_additional_speaker_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
