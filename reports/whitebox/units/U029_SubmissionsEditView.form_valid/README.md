# U029 · `SubmissionsEditView.form_valid`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/views/user.py`](../../../../src/pretalx/cfp/views/user.py) dòng 582–630 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 13 nút, E = 17 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 17 − 13 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 6 |
| File test | [`test_U029_SubmissionsEditView_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
581      @transaction.atomic
582      def form_valid(self, form):
583          if self.formset and not self.formset.is_valid():
584              return self.get(self.request, *self.args, **self.kwargs)
585  
586          old_submission_data = {}
587          old_questions_data = {}
588          old_submission = Submission.all_objects.get(pk=form.instance.pk)
589          old_submission_data = old_submission.get_instance_data() or {}
590          old_questions_data = self.qform.serialize_answers() or {}
591  
592          form.save()
593          self.qform.save()
594          self.save_formset(form.instance)
595  
596          if (
597              form.instance.state != SubmissionStates.DRAFT
598              and not form.instance._state.adding
599              and (
600                  form.has_changed()
601                  or self.qform.has_changed()
602                  or (self.formset and self.formset.has_changed())
603              )
604          ):
605              apply_field_changes(form.instance, form.changed_data)
606              new_submission_data = form.instance.get_instance_data() or {}
607              new_questions_data = self.qform.serialize_answers() or {}
608              form.instance.log_action(
609                  "pretalx.submission.update",
610                  person=self.request.user,
611                  old_data=json_roundtrip(old_submission_data | old_questions_data),
612                  new_data=json_roundtrip(new_submission_data | new_questions_data),
613              )
614          elif (
615              form.instance.state == SubmissionStates.DRAFT
616              and self.request.POST.get("action", "submit") == "dedraft"
617          ):
618              if self.submission_limit_message:
619                  messages.success(self.request, phrases.base.saved)
620                  messages.error(self.request, self.submission_limit_message)
621                  return redirect(self.object.urls.user_base)
622              url = reverse(
623                  "cfp:event.cfp.restart",
624                  kwargs={"event": self.request.event.slug, "code": form.instance.code},
625              )
626              if form.instance.access_code:
627                  url += f"?access_code={form.instance.access_code.code}"
628              return redirect(url)
629          messages.success(self.request, phrases.base.saved)
630          return redirect(self.object.urls.user_base)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L583: if self.formset and (not self.formset.is_valid())"}
  B2["L584: return self.get(self.request, *self.args, **self.kwargs)"]
  B3{"L586–596: if form.instance.state != SubmissionStates.DRAFT and (not f…"}
  B4["L605–608: apply_field_changes(form.inst… … form.instance.log_action("]
  B5{"L614: if form.instance.state == SubmissionStates.DRAFT and self.r…"}
  B6{"L618: if self.submission_limit_message"}
  B7["L619–621: messages.success(self.request… … return redirect(self.object.u…"]
  B8{"L622–626: if form.instance.access_code"}
  B9["L627: url += f#quot;?access_code={form.instance.access_code.code}#quot;"]
  B10["L628: return redirect(url)"]
  B11["L629–630: messages.success(self.request… … return redirect(self.object.u…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B11
  B5 -- Đúng --> B6
  B5 -- Sai --> B11
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 --> EXIT
  B11 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L583→L584 (Đúng) | U029-WB-05 |
| 2 | L583→L586 (Sai) | U029-WB-02, U029-WB-06, U029-WB-01, U029-WB-03, U029-WB-04 |
| 3 | L596→L605 (Đúng) | U029-WB-04 |
| 4 | L596→L614 (Sai) | U029-WB-02, U029-WB-06, U029-WB-01, U029-WB-03 |
| 5 | L614→L618 (Đúng) | U029-WB-02, U029-WB-01, U029-WB-03 |
| 6 | L614→L629 (Sai) | U029-WB-06 |
| 7 | L618→L619 (Đúng) | U029-WB-02 |
| 8 | L618→L622 (Sai) | U029-WB-01, U029-WB-03 |
| 9 | L626→L627 (Đúng) | U029-WB-03 |
| 10 | L626→L628 (Sai) | U029-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U029-WB-01 | access_code=None | expected_url='/restart/ev/SUB1/' ¦ assert resp.status_code == 302; assert redirects == [expected_url] | L583→L586 (Sai); L596→L614 (Sai); L614→L618 (Đúng); L618→L622 (Sai); L626→L628 (Sai) | Pass |
| U029-WB-02 | Kịch bản dựng trong test: submissions edit view form valid dedraft blocked by limit | assert resp.status_code == 302; assert ("error", "Limit reached") in msgs; assert redirects == ["/user/sub/"] | L583→L586 (Sai); L596→L614 (Sai); L614→L618 (Đúng); L618→L619 (Đúng) | Pass |
| U029-WB-03 | access_code=namespace(code='VIP') | expected_url='/restart/ev/SUB1/?access_code=VIP' ¦ assert resp.status_code == 302; assert redirects == [expected_url] | L583→L586 (Sai); L596→L614 (Sai); L614→L618 (Đúng); L618→L622 (Sai); L626→L627 (Đúng) | Pass |
| U029-WB-04 | Kịch bản dựng trong test: submissions edit view form valid logs changes for non draft | assert resp.status_code == 302; assert len(applied) == 1; assert len(logged) == 1; … (+2 assert) | L583→L586 (Sai); L596→L605 (Đúng) | Pass |
| U029-WB-05 | Kịch bản dựng trong test: submissions edit view form valid returns get on invalid formset | assert resp.content == b"invalid-formset" | L583→L584 (Đúng) | Pass |
| U029-WB-06 | Kịch bản dựng trong test: submissions edit view form valid skips log when unchanged | assert resp.status_code == 302; assert applied == []; assert logged == []; … (+2 assert) | L583→L586 (Sai); L596→L614 (Sai); L614→L629 (Sai) | Pass |

Test tương ứng (pytest node id):

- U029-WB-01: `Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_dedraft_redirects_to_restart[None-/restart/ev/SUB1/]`
- U029-WB-02: `Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_dedraft_blocked_by_limit`
- U029-WB-03: `Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_dedraft_redirects_to_restart[access_code0-/restart/ev/SUB1/?access_code=VIP]`
- U029-WB-04: `Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_logs_changes_for_non_draft`
- U029-WB-05: `Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_returns_get_on_invalid_formset`
- U029-WB-06: `Unit/bo_test_c2/test_U029_SubmissionsEditView_form_valid.py::test_submissions_edit_view_form_valid_skips_log_when_unchanged`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
