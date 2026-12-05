# U008 · `SubmissionContent.form_valid`

**Đã phủ đủ C2: 22/22 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/submission.py`](../../../../src/pretalx/orga/views/submission.py) dòng 675–746 |
| Độ phức tạp Radon (CC) | 26 |
| CFG | N = 27 nút, E = 37 cạnh |
| V(G) = số quyết định + 1 | 11 + 1 = 12 (= E − N + 2 = 37 − 27 + 2) |
| Nhánh C2 | 22/22 |
| Số test case | 7 |
| File test | [`test_U008_SubmissionContent_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
674      @transaction.atomic()
675      def form_valid(self, form):
676          created = form.instance._state.adding
677          speaker_form = self.new_speaker_form
678          if speaker_form and not speaker_form.is_valid():
679              return self.form_invalid(form)
680          if not self._questions_form.is_valid():
681              messages.error(self.request, phrases.base.error_saving_changes)
682              return self.get(self.request, *self.args, **self.kwargs)
683          if not created and self._formset and not self._formset.is_valid():
684              messages.error(self.request, phrases.base.error_saving_changes)
685              return self.get(self.request, *self.args, **self.kwargs)
686          self.object = form.instance
687  
688          old_submission_data = {}
689          old_questions_data = {}
690          if not created:
691              old_submission = Submission.objects.get(pk=form.instance.pk)
692              old_submission_data = old_submission.get_instance_data() or {}
693              old_questions_data = self._questions_form.serialize_answers() or {}
694  
695          form.instance.event = self.request.event
696  
697          if created:
698              try:
699                  create_submission(
700                      submission=form.instance,
701                      user=self.request.user,
702                      orga=True,
703                      tags=form.cleaned_data.get("tags"),
704                  )
705              except SubmissionError as e:
706                  messages.error(self.request, str(e))
707                  self.object = None
708                  return self.form_invalid(form)
709              self.object = form.instance
710              result = redirect(self.get_success_url())
711          else:
712              result = super().form_valid(form, skip_logging=True)
713              self.object = form.instance
714          if (scheduling := form.scheduling_kwargs()) is not None:
715              set_wip_slot(self.object, **scheduling)
716          self._questions_form.save(submission=form.instance)
717  
718          if created:
719              if speaker_form and speaker_form.has_speaker_data:
720                  try:
721                      speaker_form.add_speaker_to(form.instance, user=self.request.user)
722                  except SendMailException as exception:
723                      messages.error(self.request, str(exception))
724          elif self._formset:
725              save_related_formset(
726                  self._formset, parent=form.instance, fk_field="submission"
727              )
728  
729          if message := self.messages.get(self.permission_action):
730              messages.success(self.request, message)
731  
732          if not created and (
733              form.has_changed()
734              or self._questions_form.has_changed()
735              or (self._formset and self._formset.has_changed())
736          ):
737              new_submission_data = form.instance.get_instance_data() or {}
738              new_questions_data = self._questions_form.serialize_answers() or {}
739              form.instance.log_action(
740                  ".update",
741                  person=self.request.user,
742                  orga=True,
743                  old_data=json_roundtrip(old_submission_data | old_questions_data),
744                  new_data=json_roundtrip(new_submission_data | new_questions_data),
745              )
746          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L676–678: if speaker_form and (not speaker_form.is_valid())"}
  B2["L679: return self.form_invalid(form)"]
  B3{"L680: if not self._questions_form.is_valid()"}
  B4["L681–682: messages.error(self.request, … … return self.get(self.request,…"]
  B5{"L683: if not created and self._formset and (not self._formset.is_…"}
  B6["L684–685: messages.error(self.request, … … return self.get(self.request,…"]
  B7{"L686–690: if not created"}
  B8["L691–693: old_submission = Submission.o… … old_questions_data = self._qu…"]
  B9{"L695–697: if created"}
  B10["L698–710: try: … result = redirect(self.get_su…"]
  B11["L705–708: except SubmissionError as e: … return self.form_invalid(form)"]
  B12["L712–713: result = super().form_valid(f… … self.object = form.instance"]
  B13{"L714: if (scheduling := form.scheduling_kwargs()) is not None"}
  B14["L715: set_wip_slot(self.object, **scheduling)"]
  B15{"L716–718: if created"}
  B16{"L719: if speaker_form and speaker_form.has_speaker_data"}
  B17["L720–721: try: … speaker_form.add_speaker_to(f…"]
  B18["L722–723: except SendMailException as e… … messages.error(self.request, …"]
  B19{"L724: if self._formset"}
  B20["L725: save_related_formset("]
  B21{"L729: if (message := self.messages.get(self.permission_action))"}
  B22["L730: messages.success(self.request, message)"]
  B23{"L732: if not created and (form.has_changed() or self._questions_f…"}
  B24["L737–739: new_submission_data = form.in… … form.instance.log_action("]
  B25["L746: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B12
  B10 --> B13
  B11 --> EXIT
  B12 --> B13
  B13 -- Đúng --> B14
  B13 -- Sai --> B15
  B14 --> B15
  B15 -- Đúng --> B16
  B15 -- Sai --> B19
  B16 -- Đúng --> B17
  B16 -- Sai --> B21
  B17 --> B21
  B18 --> B21
  B19 -- Đúng --> B20
  B19 -- Sai --> B21
  B20 --> B21
  B21 -- Đúng --> B22
  B21 -- Sai --> B23
  B22 --> B23
  B23 -- Đúng --> B24
  B23 -- Sai --> B25
  B24 --> B25
  B25 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L678→L679 (Đúng) | U008-WB-06 |
| 2 | L678→L680 (Sai) | U008-WB-01, U008-WB-04, U008-WB-07, U008-WB-05, U008-WB-03, U008-WB-02 |
| 3 | L680→L681 (Đúng) | U008-WB-05 |
| 4 | L680→L683 (Sai) | U008-WB-01, U008-WB-04, U008-WB-07, U008-WB-03, U008-WB-02 |
| 5 | L683→L684 (Đúng) | U008-WB-04 |
| 6 | L683→L686 (Sai) | U008-WB-01, U008-WB-07, U008-WB-03, U008-WB-02 |
| 7 | L690→L691 (Đúng) | U008-WB-07, U008-WB-02 |
| 8 | L690→L695 (Sai) | U008-WB-01, U008-WB-03 |
| 9 | L697→L698 (Đúng) | U008-WB-01, U008-WB-03 |
| 10 | L697→L712 (Sai) | U008-WB-07, U008-WB-02 |
| 11 | L714→L715 (Đúng) | U008-WB-01 |
| 12 | L714→L716 (Sai) | U008-WB-07, U008-WB-03, U008-WB-02 |
| 13 | L718→L719 (Đúng) | U008-WB-01, U008-WB-03 |
| 14 | L718→L724 (Sai) | U008-WB-07, U008-WB-02 |
| 15 | L719→L720 (Đúng) | U008-WB-01 |
| 16 | L719→L729 (Sai) | U008-WB-03 |
| 17 | L724→L725 (Đúng) | U008-WB-02 |
| 18 | L724→L729 (Sai) | U008-WB-07 |
| 19 | L729→L730 (Đúng) | U008-WB-01, U008-WB-07, U008-WB-02 |
| 20 | L729→L732 (Sai) | U008-WB-03 |
| 21 | L732→L737 (Đúng) | U008-WB-02 |
| 22 | L732→L746 (Sai) | U008-WB-01, U008-WB-07, U008-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U008-WB-01 | Kịch bản dựng trong test: submission content form valid create with scheduling and speaker mail error | assert response.status_code == 302; assert response.url == "/orga/submissions/SUB1/"; assert wip_calls == [(form.instance, {"room": 1})]; … (+2 assert) | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L695 (Sai); L697→L698 (Đúng); L714→L715 (Đúng); L718→L719 (Đúng); L719→L720 (Đúng); L729→L730 (Đúng); L732→L746 (Sai) | Pass |
| U008-WB-02 | Kịch bản dựng trong test: submission content form valid update with formset and change logging | assert result == "super-result"; assert saved_formsets == [(formset, form.instance, "submission")]; assert len(success_msgs) == 1; … (+2 assert) | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L691 (Đúng); L697→L712 (Sai); L714→L716 (Sai); L718→L724 (Sai); L724→L725 (Đúng); L729→L730 (Đúng); L732→L737 (Đúng) | Pass |
| U008-WB-03 | Kịch bản dựng trong test: submission content form valid create without speaker data | assert response.status_code == 302; assert error_msgs == []; assert success_msgs == [] | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L695 (Sai); L697→L698 (Đúng); L714→L716 (Sai); L718→L719 (Đúng); L719→L729 (Sai); L729→L732 (Sai); L732→L746 (Sai) | Pass |
| U008-WB-04 | Kịch bản dựng trong test: submission content form valid invalid formset on update | assert result == ("get-fallback",); assert len(error_msgs) == 1 | L678→L680 (Sai); L680→L683 (Sai); L683→L684 (Đúng) | Pass |
| U008-WB-05 | Kịch bản dựng trong test: submission content form valid invalid questions form | assert result == ("get-fallback",); assert len(error_msgs) == 1 | L678→L680 (Sai); L680→L681 (Đúng) | Pass |
| U008-WB-06 | Kịch bản dựng trong test: submission content form valid invalid speaker form | assert result == ("invalid", form) | L678→L679 (Đúng) | Pass |
| U008-WB-07 | Kịch bản dựng trong test: submission content form valid update without formset or changes | assert result == "super-result"; assert len(success_msgs) == 1; assert logged == [] | L678→L680 (Sai); L680→L683 (Sai); L683→L686 (Sai); L690→L691 (Đúng); L697→L712 (Sai); L714→L716 (Sai); L718→L724 (Sai); L724→L729 (Sai); L729→L730 (Đúng); L732→L746 (Sai) | Pass |

Test tương ứng (pytest node id):

- U008-WB-01: `Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_create_with_scheduling_and_speaker_mail_error`
- U008-WB-02: `Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_update_with_formset_and_change_logging`
- U008-WB-03: `Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_create_without_speaker_data`
- U008-WB-04: `Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_invalid_formset_on_update`
- U008-WB-05: `Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_invalid_questions_form`
- U008-WB-06: `Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_invalid_speaker_form`
- U008-WB-07: `Unit/bo_test_c2/test_U008_SubmissionContent_form_valid.py::test_submission_content_form_valid_update_without_formset_or_changes`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
