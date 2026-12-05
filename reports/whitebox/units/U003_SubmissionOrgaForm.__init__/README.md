# U003 · `SubmissionOrgaForm.__init__`

**Đã phủ đủ C2: 34/34 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/submission.py`](../../../../src/pretalx/submission/interfaces/forms/submission.py) dòng 320–417 |
| Độ phức tạp Radon (CC) | 30 |
| CFG | N = 37 nút, E = 53 cạnh |
| V(G) = số quyết định + 1 | 17 + 1 = 18 (= E − N + 2 = 53 − 37 + 2) |
| Nhánh C2 | 34/34 |
| Số test case | 1 |
| File test | [`test_submission_forms_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_forms_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
320      def __init__(self, event, anonymise=False, **kwargs):
321          self.event = event
322          initial_slot = {}
323          instance = kwargs.get("instance")
324          if instance and not instance._state.adding:
325              slot = (
326                  instance.slots.filter(schedule__version__isnull=True)
327                  .select_related("room")
328                  .filter(start__isnull=False)
329                  .order_by("start")
330                  .first()
331              )
332              if slot:
333                  initial_slot = {
334                      "room": slot.room,
335                      "start": slot.local_start,
336                      "end": slot.local_end,
337                  }
338          if anonymise:
339              kwargs.pop("initial", None)
340              initial = {}
341              instance = kwargs.pop("instance", None)
342              previous_data = instance.anonymised or {}
343              for key in self._meta.fields:
344                  initial[key] = (
345                      previous_data.get(key) or getattr(instance, key, None) or ""
346                  )
347                  if hasattr(initial[key], "all"):  # Tags, for the moment
348                      initial[key] = initial[key].all()
349              kwargs["initial"] = initial
350          kwargs["initial"] = kwargs.get("initial") or {}
351          kwargs["initial"].update(initial_slot)
352          super().__init__(**kwargs)
353          if "submission_type" in self.fields:
354              self.fields["submission_type"].queryset = self.event.submission_types.all()
355          if not self.event.tags.exists():
356              self.fields.pop("tags", None)
357          elif "tags" in self.fields:
358              self.fields["tags"].queryset = self.event.tags.all()
359              self.fields["tags"].required = False
360  
361          if self.instance._state.adding and not anonymise:
362              state_field = self.fields["state"]
363              state_field.choices = [
364                  choice
365                  for choice in state_field.choices
366                  if choice[0] != SubmissionStates.DRAFT
367              ]
368              state_field.initial = SubmissionStates.SUBMITTED
369          else:
370              self.fields.pop("state", None)
371          if (
372              self.instance._state.adding
373              or self.instance.state in SubmissionStates.accepted_states
374          ):
375              self.fields["room"] = forms.ModelChoiceField(
376                  required=False,
377                  queryset=event.rooms.visible(),
378                  label=TalkSlot._meta.get_field("room").verbose_name,
379                  initial=initial_slot.get("room"),
380                  widget=EnhancedSelect,
381              )
382              self.fields["start"] = DateTimeField(
383                  required=False,
384                  label=TalkSlot._meta.get_field("start").verbose_name,
385                  widget=HtmlDateTimeInput,
386                  initial=initial_slot.get("start"),
387              )
388              self.fields["end"] = DateTimeField(
389                  required=False,
390                  label=TalkSlot._meta.get_field("end").verbose_name,
391                  widget=HtmlDateTimeInput,
392                  initial=initial_slot.get("end"),
393              )
394          if "abstract" in self.fields:
395              self.fields["abstract"].widget.attrs["rows"] = 2
396          if not event.get_feature_flag("present_multiple_times"):
397              self.fields.pop("slot_count", None)
398          if not event.has_active_tracks:
399              self.fields.pop("track", None)
400          elif "track" in self.fields:
401              self.fields["track"].queryset = event.tracks.all()
402          if "content_locale" in self.fields:
403              if len(event.content_locales) == 1:
404                  self.fields.pop("content_locale")
405              else:
406                  self.fields["content_locale"].choices = self.event.named_content_locales
407          # If duration is not required, point out that the default is the session type's duration,
408          # but only if there is more than one session type, because otherwise users will be
409          # confused what that is.
410          if (
411              "duration" in self.fields
412              and not self.fields["duration"].required
413              and "submission_type" in self.fields
414              and len(self.fields["submission_type"].queryset) > 1
415          ):
416              self.fields["duration"].help_text += " " + str(phrases.base.duration_help)
417          self._configure_attendee_signup_required()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L321–324: if instance and (not instance._state.adding)"}
  B2{"L325–332: if slot"}
  B3["L333: initial_slot = {"]
  B4{"L338: if anonymise"}
  B5["L339–342: kwargs.pop(#quot;initial#quot… … previous_data = instance.anon…"]
  B6{"L343: for key in self._meta.fields"}
  B7{"L344–347: if hasattr(initial[key], 'all')"}
  B8["L348: initial[key] = initial[key].all()"]
  B9["L349: kwargs[#quot;initial#quot;] = initial"]
  B10{"L350–353: if 'submission_type' in self.fields"}
  B11["L354: self.fields[#quot;submission_type#quot;].queryset = self.event.submis…"]
  B12{"L355: if not self.event.tags.exists()"}
  B13["L356: self.fields.pop(#quot;tags#quot;, None)"]
  B14{"L357: if 'tags' in self.fields"}
  B15["L358–359: self.fields[#quot;tags#quot;]… … self.fields[#quot;tags#quot;]…"]
  B16{"L361: if self.instance._state.adding and (not anonymise)"}
  B17["L362–368: state_field = self.fields[#qu… … state_field.initial = Submiss…"]
  B18["L370: self.fields.pop(#quot;state#quot;, None)"]
  B19{"L371: if self.instance._state.adding or self.instance.state in Su…"}
  B20["L375–388: self.fields[#quot;room#quot;]… … self.fields[#quot;end#quot;] …"]
  B21{"L394: if 'abstract' in self.fields"}
  B22["L395: self.fields[#quot;abstract#quot;].widget.attrs[#quot;rows#quot;] = 2"]
  B23{"L396: if not event.get_feature_flag('present_multiple_times')"}
  B24["L397: self.fields.pop(#quot;slot_count#quot;, None)"]
  B25{"L398: if not event.has_active_tracks"}
  B26["L399: self.fields.pop(#quot;track#quot;, None)"]
  B27{"L400: if 'track' in self.fields"}
  B28["L401: self.fields[#quot;track#quot;].queryset = event.tracks.all()"]
  B29{"L402: if 'content_locale' in self.fields"}
  B30{"L403: if len(event.content_locales) == 1"}
  B31["L404: self.fields.pop(#quot;content_locale#quot;)"]
  B32["L406: self.fields[#quot;content_locale#quot;].choices = self.event.named_co…"]
  B33{"L410: if 'duration' in self.fields and (not self.fields['duration…"}
  B34["L416: self.fields[#quot;duration#quot;].help_text += #quot; #quot; + str(phrases.base…"]
  B35["L417: self._configure_attendee_signup_required()"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B4
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B4
  B4 -- Đúng --> B5
  B4 -- Sai --> B10
  B5 --> B6
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B9
  B7 -- Sai --> B6
  B7 -- Đúng --> B8
  B8 --> B6
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B16
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B16
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> B19
  B18 --> B19
  B19 -- Đúng --> B20
  B19 -- Sai --> B21
  B20 --> B21
  B21 -- Đúng --> B22
  B21 -- Sai --> B23
  B22 --> B23
  B23 -- Đúng --> B24
  B23 -- Sai --> B25
  B24 --> B25
  B25 -- Đúng --> B26
  B25 -- Sai --> B27
  B26 --> B29
  B27 -- Đúng --> B28
  B27 -- Sai --> B29
  B28 --> B29
  B29 -- Đúng --> B30
  B29 -- Sai --> B33
  B30 -- Đúng --> B31
  B30 -- Sai --> B32
  B31 --> B33
  B32 --> B33
  B33 -- Đúng --> B34
  B33 -- Sai --> B35
  B34 --> B35
  B35 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L324→L325 (Đúng) | U003-WB-01 |
| 2 | L324→L338 (Sai) | U003-WB-01 |
| 3 | L332→L333 (Đúng) | U003-WB-01 |
| 4 | L332→L338 (Sai) | U003-WB-01 |
| 5 | L338→L339 (Đúng) | U003-WB-01 |
| 6 | L338→L350 (Sai) | U003-WB-01 |
| 7 | L343→L344 (lặp) | U003-WB-01 |
| 8 | L343→L349 (thoát vòng lặp) | U003-WB-01 |
| 9 | L347→L343 (Sai) | U003-WB-01 |
| 10 | L347→L348 (Đúng) | U003-WB-01 |
| 11 | L353→L354 (Đúng) | U003-WB-01 |
| 12 | L353→L355 (Sai) | U003-WB-01 |
| 13 | L355→L356 (Đúng) | U003-WB-01 |
| 14 | L355→L357 (Sai) | U003-WB-01 |
| 15 | L357→L358 (Đúng) | U003-WB-01 |
| 16 | L357→L361 (Sai) | U003-WB-01 |
| 17 | L361→L362 (Đúng) | U003-WB-01 |
| 18 | L361→L370 (Sai) | U003-WB-01 |
| 19 | L371→L375 (Đúng) | U003-WB-01 |
| 20 | L371→L394 (Sai) | U003-WB-01 |
| 21 | L394→L395 (Đúng) | U003-WB-01 |
| 22 | L394→L396 (Sai) | U003-WB-01 |
| 23 | L396→L397 (Đúng) | U003-WB-01 |
| 24 | L396→L398 (Sai) | U003-WB-01 |
| 25 | L398→L399 (Đúng) | U003-WB-01 |
| 26 | L398→L400 (Sai) | U003-WB-01 |
| 27 | L400→L401 (Đúng) | U003-WB-01 |
| 28 | L400→L402 (Sai) | U003-WB-01 |
| 29 | L402→L403 (Đúng) | U003-WB-01 |
| 30 | L402→L410 (Sai) | U003-WB-01 |
| 31 | L403→L404 (Đúng) | U003-WB-01 |
| 32 | L403→L406 (Sai) | U003-WB-01 |
| 33 | L410→L416 (Đúng) | U003-WB-01 |
| 34 | L410→L417 (Sai) | U003-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U003-WB-01 | Kịch bản dựng trong test: submission orga form init new and existing branches | assert "state" in form_new.fields; assert all( choice[0] != SubmissionStates.DRAFT for choice in form_new.fields["state"].choices ); assert form_new.fields["state"].initial == SubmissionStates.SUBMITTED; … (+13 assert) | L324→L325 (Đúng); L324→L338 (Sai); L332→L333 (Đúng); L332→L338 (Sai); L338→L339 (Đúng); L338→L350 (Sai); L343→L344 (lặp); L343→L349 (thoát vòng lặp); L347→L343 (Sai); L347→L348 (Đúng); L353→L354 (Đúng); L353→L355 (Sai); L355→L356 (Đúng); L355→L357 (Sai); L357→L358 (Đúng); L357→L361 (Sai); L361→L362 (Đúng); L361→L370 (Sai); L371→L375 (Đúng); L371→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L397 (Đúng); L396→L398 (Sai); L398→L399 (Đúng); L398→L400 (Sai); L400→L401 (Đúng); L400→L402 (Sai); L402→L403 (Đúng); L402→L410 (Sai); L403→L404 (Đúng); L403→L406 (Sai); L410→L416 (Đúng); L410→L417 (Sai) | Pass |

Test tương ứng (pytest node id):

- U003-WB-01: `Unit/whitebox/test_submission_forms_submission_units.py::test_submission_orga_form_init_new_and_existing_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
