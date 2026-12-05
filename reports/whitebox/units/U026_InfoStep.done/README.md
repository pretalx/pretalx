# U026 · `InfoStep.done`

**Đã phủ đủ C2: 24/24 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/cfp/flow/steps.py`](../../../../src/pretalx/cfp/flow/steps.py) dòng 218–287 |
| Độ phức tạp Radon (CC) | 18 |
| CFG | N = 24 nút, E = 35 cạnh |
| V(G) = số quyết định + 1 | 12 + 1 = 13 (= E − N + 2 = 35 − 24 + 2) |
| Nhánh C2 | 24/24 |
| Số test case | 6 |
| File test | [`test_cfp_flow_steps_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_cfp_flow_steps_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
218      def done(self, request, draft=False):
219          self.request = request
220          form = self.get_form(from_storage=True)
221          form.is_valid()
222  
223          if access_code := getattr(request, "access_code", None):
224              # Access code redemption is deferred to ``create_submission`` /
225              # ``submit_draft`` so drafts do not consume codes.
226              form.instance.access_code = access_code
227  
228          if form.instance._state.adding:
229              # New proposal or new draft.
230              form.instance.event = self.event
231              form.instance.state = (
232                  SubmissionStates.DRAFT if draft else SubmissionStates.SUBMITTED
233              )
234              form.save(commit=False)  # Apply default values
235              submission = create_submission(
236                  submission=form.instance,
237                  user=request.user,
238                  speakers=[request.user],
239                  tags=form.cleaned_data.get("tags") or (),
240                  invite_addresses=form.cleaned_data.get("additional_speaker"),
241                  send_initial_mails=not draft,
242              )
243          else:
244              submission = form.save()
245              emails = form.cleaned_data.get("additional_speaker") or []
246              if not draft and submission.state == SubmissionStates.DRAFT:
247                  submit_draft(submission, user=request.user, invite_addresses=emails)
248              else:
249                  apply_invite_addresses(submission, emails, sender=request.user)
250  
251          if self._resources_enabled:
252              formset = self.get_resource_formset(
253                  submission=submission, from_storage=True
254              )
255              if formset and formset.is_valid():
256                  for resource_form in formset.forms:
257                      if resource_form.cleaned_data.get("DELETE"):
258                          if resource_form.instance.pk:
259                              resource_form.instance.delete()
260                      elif resource_form.has_changed():
261                          # Existing resources arrive bound to their pk via the
262                          # hidden id field, so save() updates in place; new
263                          # resources need the submission attached first.
264                          resource = resource_form.save(commit=False)
265                          resource.submission = submission
266                          resource.save()
267  
268          message = _(
269              "Congratulations, you’ve submitted your proposal! You can continue to make changes to it "
270              "up to the submission deadline, and you will be notified of any changes or questions."
271          )
272          if request.user.email_verification_state == EmailVerificationState.UNVERIFIED:
273              if draft:
274                  message = _(
275                      "Your draft has been saved. Confirm your email address to continue."
276                  )
277              else:
278                  message = _(
279                      "Congratulations, you’ve submitted your proposal! Confirm your email address to continue."
280                  )
281          elif draft:
282              message = _(
283                  "Your draft was saved. You can continue to edit it as long as the CfP is open."
284              )
285          messages.success(self.request, message)
286  
287          request.submission = submission
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L219–223: if (access_code := getattr(request, 'access_code', None))"}
  B2["L226: form.instance.access_code = access_code"]
  B3{"L228: if form.instance._state.adding"}
  B4["L230–235: form.instance.event = self.ev… … submission = create_submissio…"]
  B5{"L244–246: if not draft and submission.state == SubmissionStates.DRAFT"}
  B6["L247: submit_draft(submission, user=request.user, invite_addresse…"]
  B7["L249: apply_invite_addresses(submission, emails, sender=request.u…"]
  B8{"L251: if self._resources_enabled"}
  B9{"L252–255: if formset and formset.is_valid()"}
  B10{"L256: for resource_form in formset.forms"}
  B11{"L257: if resource_form.cleaned_data.get('DELETE')"}
  B12{"L258: if resource_form.instance.pk"}
  B13["L259: resource_form.instance.delete()"]
  B14{"L260: if resource_form.has_changed()"}
  B15["L264–266: resource = resource_form.save… … resource.save()"]
  B16{"L268–272: if request.user.email_verification_state == EmailVerificati…"}
  B17{"L273: if draft"}
  B18["L274: message = _("]
  B19["L278: message = _("]
  B20{"L281: if draft"}
  B21["L282: message = _("]
  B22["L285–287: messages.success(self.request… … request.submission = submissi…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B8
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B16
  B9 -- Đúng --> B10
  B9 -- Sai --> B16
  B10 -- lặp --> B11
  B10 -- thoát vòng lặp --> B16
  B11 -- Đúng --> B12
  B11 -- Sai --> B14
  B12 -- Sai --> B10
  B12 -- Đúng --> B13
  B13 --> B10
  B14 -- Sai --> B10
  B14 -- Đúng --> B15
  B15 --> B10
  B16 -- Đúng --> B17
  B16 -- Sai --> B20
  B17 -- Đúng --> B18
  B17 -- Sai --> B19
  B18 --> B22
  B19 --> B22
  B20 -- Đúng --> B21
  B20 -- Sai --> B22
  B21 --> B22
  B22 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L223→L226 (Đúng) | U026-WB-02 |
| 2 | L223→L228 (Sai) | U026-WB-01, U026-WB-06, U026-WB-04, U026-WB-05, U026-WB-03 |
| 3 | L228→L230 (Đúng) | U026-WB-04, U026-WB-03, U026-WB-02 |
| 4 | L228→L244 (Sai) | U026-WB-01, U026-WB-06, U026-WB-05 |
| 5 | L246→L247 (Đúng) | U026-WB-06 |
| 6 | L246→L249 (Sai) | U026-WB-01, U026-WB-05 |
| 7 | L251→L252 (Đúng) | U026-WB-01, U026-WB-05 |
| 8 | L251→L268 (Sai) | U026-WB-06, U026-WB-04, U026-WB-03, U026-WB-02 |
| 9 | L255→L256 (Đúng) | U026-WB-01 |
| 10 | L255→L268 (Sai) | U026-WB-05 |
| 11 | L256→L257 (lặp) | U026-WB-01 |
| 12 | L256→L268 (thoát vòng lặp) | U026-WB-01 |
| 13 | L257→L258 (Đúng) | U026-WB-01 |
| 14 | L257→L260 (Sai) | U026-WB-01 |
| 15 | L258→L256 (Sai) | U026-WB-01 |
| 16 | L258→L259 (Đúng) | U026-WB-01 |
| 17 | L260→L256 (Sai) | U026-WB-01 |
| 18 | L260→L264 (Đúng) | U026-WB-01 |
| 19 | L272→L273 (Đúng) | U026-WB-03, U026-WB-02 |
| 20 | L272→L281 (Sai) | U026-WB-01, U026-WB-06, U026-WB-04, U026-WB-05 |
| 21 | L273→L274 (Đúng) | U026-WB-02 |
| 22 | L273→L278 (Sai) | U026-WB-03 |
| 23 | L281→L282 (Đúng) | U026-WB-04 |
| 24 | L281→L285 (Sai) | U026-WB-01, U026-WB-06, U026-WB-05 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U026-WB-01 | Kịch bản dựng trong test: info step done handles resource formset branches | assert deleted == [5]; assert saved_resources == [new_resource_obj]; assert new_resource_obj.submission is submission | L223→L228 (Sai); L228→L244 (Sai); L246→L249 (Sai); L251→L252 (Đúng); L255→L256 (Đúng); L256→L257 (lặp); L256→L268 (thoát vòng lặp); L257→L258 (Đúng); L257→L260 (Sai); L258→L256 (Sai); L258→L259 (Đúng); L260→L256 (Sai); L260→L264 (Đúng); L272→L281 (Sai); L281→L285 (Sai) | Pass |
| U026-WB-02 | draft=True; verified=False; access_code='CODE1' | expected_state=SubmissionStates.DRAFT; expected_snippet='Confirm your email' ¦ assert instance.event is event; assert instance.state == expected_state; assert instance.access_code == access_code; … (+4 assert) | L223→L226 (Đúng); L228→L230 (Đúng); L251→L268 (Sai); L272→L273 (Đúng); L273→L274 (Đúng) | Pass |
| U026-WB-03 | draft=False; verified=False; access_code=None | expected_state=SubmissionStates.SUBMITTED; expected_snippet='Confirm your email' ¦ assert instance.event is event; assert instance.state == expected_state; assert instance.access_code == access_code; … (+4 assert) | L223→L228 (Sai); L228→L230 (Đúng); L251→L268 (Sai); L272→L273 (Đúng); L273→L278 (Sai) | Pass |
| U026-WB-04 | draft=True; verified=True; access_code=None | expected_state=SubmissionStates.DRAFT; expected_snippet='draft was saved' ¦ assert instance.event is event; assert instance.state == expected_state; assert instance.access_code == access_code; … (+4 assert) | L223→L228 (Sai); L228→L230 (Đúng); L251→L268 (Sai); L272→L281 (Sai); L281→L282 (Đúng) | Pass |
| U026-WB-05 | Kịch bản dựng trong test: info step done skips invalid resource formset | assert request.submission is submission | L223→L228 (Sai); L228→L244 (Sai); L246→L249 (Sai); L251→L252 (Đúng); L255→L268 (Sai); L272→L281 (Sai); L281→L285 (Sai) | Pass |
| U026-WB-06 | draft=False; initial_state=SubmissionStates.DRAFT | expect_submit_draft=True ¦ assert len(draft_calls) == 1; assert invite_calls == []; assert draft_calls == []; … (+1 assert) | L223→L228 (Sai); L228→L244 (Sai); L246→L247 (Đúng); L251→L268 (Sai); L272→L281 (Sai); L281→L285 (Sai) | Pass |

Test tương ứng (pytest node id):

- U026-WB-01: `Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_handles_resource_formset_branches`
- U026-WB-02: `Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_creating_new_submission_branches[True-False-CODE1-draft-Confirm your email]`
- U026-WB-03: `Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_creating_new_submission_branches[False-False-None-submitted-Confirm your email]`
- U026-WB-04: `Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_creating_new_submission_branches[True-True-None-draft-draft was saved]`
- U026-WB-05: `Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_skips_invalid_resource_formset`
- U026-WB-06: `Unit/whitebox/test_cfp_flow_steps_units.py::test_info_step_done_updating_existing_submission_branches[False-draft-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
