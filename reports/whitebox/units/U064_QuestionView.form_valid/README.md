# U064 · `QuestionView.form_valid`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/cfp.py`](../../../../src/pretalx/orga/views/cfp.py) dòng 415–462 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 17 nút, E = 23 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 23 − 17 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 5 |
| File test | [`test_U064_QuestionView_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U064_QuestionView_form_valid.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
415      def form_valid(self, form):
416          form.instance.event = self.request.event
417          created = form.instance._state.adding
418          save_options = False
419          if form.cleaned_data.get("variant") in ("choices", "multiple_choice"):
420              changed_options = [
421                  option_form
422                  for option_form in self.formset
423                  if option_form.has_changed()
424                  and (option_form.instance.pk or not option_form["DELETE"].value())
425              ]
426              if form.cleaned_data.get("options") and changed_options:
427                  messages.error(
428                      self.request,
429                      _(
430                          "You cannot change the options and upload an option file at the same time."
431                      ),
432                  )
433                  return self.form_invalid(form)
434              if not form.cleaned_data.get("options"):
435                  if not self.formset.is_valid():
436                      return self.form_invalid(form)
437                  save_options = True
438  
439          old_data = {}
440          if not created:
441              old_obj = self.request.event.questions(manager="all_objects").get(
442                  pk=form.instance.pk
443              )
444              old_data = old_obj.get_instance_data()
445  
446          result = super().form_valid(form, skip_logging=True)
447  
448          if save_options:
449              save_related_formset(self.formset, parent=self.object, fk_field="question")
450  
451          if created:
452              form.instance.log_action(".create", person=self.request.user, orga=True)
453          else:
454              form.instance.log_action(
455                  ".update",
456                  person=self.request.user,
457                  orga=True,
458                  old_data=old_data,
459                  new_data=form.instance.get_instance_data(),
460              )
461  
462          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L416–419: if form.cleaned_data.get('variant') in ('choices', 'multipl…"}
  B2{"L420–426: if form.cleaned_data.get('options') and changed_options"}
  B3["L427–433: messages.error( … return self.form_invalid(form)"]
  B4{"L434: if not form.cleaned_data.get('options')"}
  B5{"L435: if not self.formset.is_valid()"}
  B6["L436: return self.form_invalid(form)"]
  B7["L437: save_options = True"]
  B8{"L439–440: if not created"}
  B9["L441–444: old_obj = self.request.event.… … old_data = old_obj.get_instan…"]
  B10{"L446–448: if save_options"}
  B11["L449: save_related_formset(self.formset, parent=self.object, fk_f…"]
  B12{"L451: if created"}
  B13["L452: form.instance.log_action(#quot;.create#quot;, person=self.request.use…"]
  B14["L454: form.instance.log_action("]
  B15["L462: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B8
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B8
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> B12
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B15
  B14 --> B15
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L419→L420 (Đúng) | U064-WB-04, U064-WB-02, U064-WB-01, U064-WB-05 |
| 2 | L419→L439 (Sai) | U064-WB-03 |
| 3 | L426→L427 (Đúng) | U064-WB-05 |
| 4 | L426→L434 (Sai) | U064-WB-04, U064-WB-02, U064-WB-01 |
| 5 | L434→L435 (Đúng) | U064-WB-04, U064-WB-01 |
| 6 | L434→L439 (Sai) | U064-WB-02 |
| 7 | L435→L436 (Đúng) | U064-WB-04 |
| 8 | L435→L437 (Sai) | U064-WB-01 |
| 9 | L440→L441 (Đúng) | U064-WB-02 |
| 10 | L440→L446 (Sai) | U064-WB-01, U064-WB-03 |
| 11 | L448→L449 (Đúng) | U064-WB-01 |
| 12 | L448→L451 (Sai) | U064-WB-02, U064-WB-03 |
| 13 | L451→L452 (Đúng) | U064-WB-01, U064-WB-03 |
| 14 | L451→L454 (Sai) | U064-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U064-WB-01 | Kịch bản dựng trong test: question view form valid creates and saves options | assert result == "valid-result"; assert len(recorded["save_formset"]) == 1; assert recorded["log"][0][0] == ".create" | L419→L420 (Đúng); L426→L434 (Sai); L434→L435 (Đúng); L435→L437 (Sai); L440→L446 (Sai); L448→L449 (Đúng); L451→L452 (Đúng) | Pass |
| U064-WB-02 | Kịch bản dựng trong test: question view form valid updates without saving options | assert result == "valid-result"; assert recorded["save_formset"] == []; assert recorded["log"][0][0] == ".update"; … (+1 assert) | L419→L420 (Đúng); L426→L434 (Sai); L434→L439 (Sai); L440→L441 (Đúng); L448→L451 (Sai); L451→L454 (Sai) | Pass |
| U064-WB-03 | Kịch bản dựng trong test: question view form valid non choice variant | assert result == "valid-result"; assert recorded["save_formset"] == [] | L419→L439 (Sai); L440→L446 (Sai); L448→L451 (Sai); L451→L452 (Đúng) | Pass |
| U064-WB-04 | Kịch bản dựng trong test: question view form valid rejects invalid formset | assert result == "invalid"; assert recorded["error"] == [] | L419→L420 (Đúng); L426→L434 (Sai); L434→L435 (Đúng); L435→L436 (Đúng) | Pass |
| U064-WB-05 | Kịch bản dựng trong test: question view form valid rejects options file and changed formset | assert result == "invalid"; assert len(recorded["error"]) == 1 | L419→L420 (Đúng); L426→L427 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U064-WB-01: `Unit/bo_test_c2/test_U064_QuestionView_form_valid.py::test_question_view_form_valid_creates_and_saves_options`
- U064-WB-02: `Unit/bo_test_c2/test_U064_QuestionView_form_valid.py::test_question_view_form_valid_updates_without_saving_options`
- U064-WB-03: `Unit/bo_test_c2/test_U064_QuestionView_form_valid.py::test_question_view_form_valid_non_choice_variant`
- U064-WB-04: `Unit/bo_test_c2/test_U064_QuestionView_form_valid.py::test_question_view_form_valid_rejects_invalid_formset`
- U064-WB-05: `Unit/bo_test_c2/test_U064_QuestionView_form_valid.py::test_question_view_form_valid_rejects_options_file_and_changed_formset`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
