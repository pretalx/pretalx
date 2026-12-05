# U037 · `SpeakerMergeForm.__init__`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/person/interfaces/forms/profile.py`](../../../../src/pretalx/person/interfaces/forms/profile.py) dòng 250–316 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 16 nút, E = 21 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 21 − 16 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 2 |
| File test | [`test_U037_SpeakerMergeForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U037_SpeakerMergeForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
250      def __init__(self, *args, merged, survivor, **kwargs):
251          self.merged = merged
252          self.survivor = survivor
253          self.event = merged.event
254          super().__init__(*args, **kwargs)
255          self.items = []
256          locale_names = dict(self.event.named_locales)
257          for field in MERGE_PROFILE_FIELDS:
258              merged_value = getattr(merged, field) or ""
259              survivor_value = getattr(survivor, field) or ""
260              if field == "locale":
261                  merged_value = locale_names.get(merged_value, merged_value)
262                  survivor_value = locale_names.get(survivor_value, survivor_value)
263              self._add_item(
264                  field,
265                  label=cfp_field_label(
266                      self.event,
267                      field,
268                      default=SpeakerProfile._meta.get_field(field).verbose_name,
269                  ),
270                  kind="markdown" if field == "biography" else "text",
271                  merged_value=merged_value,
272                  survivor_value=survivor_value,
273              )
274          if merged.profile_picture_id or survivor.profile_picture_id:
275              self._add_item(
276                  "picture",
277                  label=_("Profile picture"),
278                  kind="picture",
279                  merged_value=merged.profile_picture,
280                  survivor_value=survivor.profile_picture,
281              )
282          merged_availabilities = list(merged.availabilities.all())
283          survivor_availabilities = list(survivor.availabilities.all())
284          if merged_availabilities or survivor_availabilities:
285              self._add_item(
286                  "availability",
287                  label=_("Availability"),
288                  kind="availability",
289                  merged_value=merged_availabilities,
290                  survivor_value=survivor_availabilities,
291              )
292          questions = active_questions(self.event, target=QuestionTarget.SPEAKER)
293          merged_answers = {
294              answer.question_id: answer
295              for answer in merged.answers.filter(question__in=questions).select_related(
296                  "question"
297              )
298          }
299          survivor_answers = {
300              answer.question_id: answer
301              for answer in survivor.answers.filter(
302                  question__in=questions
303              ).select_related("question")
304          }
305          for question in questions:
306              merged_answer = merged_answers.get(question.pk)
307              survivor_answer = survivor_answers.get(question.pk)
308              if not merged_answer and not survivor_answer:
309                  continue
310              self._add_item(
311                  f"question_{question.pk}",
312                  label=question.question,
313                  kind="text",
314                  merged_value=merged_answer.answer_string if merged_answer else "",
315                  survivor_value=survivor_answer.answer_string if survivor_answer else "",
316              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L251–256: self.merged = merged … locale_names = dict(self.even…"]
  B2{"L257: for field in MERGE_PROFILE_FIELDS"}
  B3{"L258–260: if field == 'locale'"}
  B4["L261–262: merged_value = locale_names.g… … survivor_value = locale_names…"]
  B5["L263: self._add_item("]
  B6{"L274: if merged.profile_picture_id or survivor.profile_picture_id"}
  B7["L275: self._add_item("]
  B8{"L282–284: if merged_availabilities or survivor_availabilities"}
  B9["L285: self._add_item("]
  B10["L292–299: questions = active_questions(… … survivor_answers = {"]
  B11{"L305: for question in questions"}
  B12{"L306–308: if not merged_answer and (not survivor_answer)"}
  B13["L309: continue"]
  B14["L310: self._add_item("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B6
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 --> B2
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 --> B11
  B11 -- lặp --> B12
  B11 -- thoát vòng lặp --> EXIT
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B11
  B14 --> B11
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L257→L258 (lặp) | U037-WB-01, U037-WB-02 |
| 2 | L257→L274 (thoát vòng lặp) | U037-WB-01, U037-WB-02 |
| 3 | L260→L261 (Đúng) | U037-WB-01, U037-WB-02 |
| 4 | L260→L263 (Sai) | U037-WB-01, U037-WB-02 |
| 5 | L274→L275 (Đúng) | U037-WB-01 |
| 6 | L274→L282 (Sai) | U037-WB-02 |
| 7 | L284→L285 (Đúng) | U037-WB-01 |
| 8 | L284→L292 (Sai) | U037-WB-02 |
| 9 | L305→L306 (lặp) | U037-WB-01 |
| 10 | L305→thoát hàm (thoát vòng lặp) | U037-WB-01, U037-WB-02 |
| 11 | L308→L309 (Đúng) | U037-WB-01 |
| 12 | L308→L310 (Sai) | U037-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U037-WB-01 | Kịch bản dựng trong test: speaker merge form init populates diff items | assert "name" in item_names; assert "biography" in item_names; assert "email" in item_names; … (+6 assert) | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L275 (Đúng); L284→L285 (Đúng); L305→L306 (lặp); L305→thoát hàm (thoát vòng lặp); L308→L309 (Đúng); L308→L310 (Sai) | Pass |
| U037-WB-02 | Kịch bản dựng trong test: speaker merge form init omits picture and availability when empty | assert form.items == [] | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L282 (Sai); L284→L292 (Sai); L305→thoát hàm (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U037-WB-01: `Unit/bo_test_c2/test_U037_SpeakerMergeForm___init.py::test_speaker_merge_form_init_populates_diff_items`
- U037-WB-02: `Unit/bo_test_c2/test_U037_SpeakerMergeForm___init.py::test_speaker_merge_form_init_omits_picture_and_availability_when_empty`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
