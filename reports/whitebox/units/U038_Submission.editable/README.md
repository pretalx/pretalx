# U038 · `Submission.editable`

**Đã phủ đủ C2: 10/10 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/models/submission.py`](../../../../src/pretalx/submission/models/submission.py) dòng 353–393 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 14 nút, E = 18 cạnh |
| V(G) = số quyết định + 1 | 5 + 1 = 6 (= E − N + 2 = 18 − 14 + 2) |
| Nhánh C2 | 10/10 |
| Số test case | 6 |
| File test | [`test_submission_models_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_models_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
352      @cached_property
353      def editable(self) -> bool:
354          """
355          Checks if the speaker is currently allowed to edit the submission.
356          """
357          try:
358              event = self.event
359          except ObjectDoesNotExist:
360              # Unsaved submissions can always be edited
361              return True
362          deadline = self.submission_type.deadline or event.cfp.deadline
363          deadline_open = (not deadline) or now() <= deadline
364  
365          if self.state == SubmissionStates.DRAFT:
366              # We have to check if we comply with the standard submission requirements if
367              # we are in a draft state, as drafts should only be editable when they could
368              # also be submitted.
369              # For existing drafts with access codes, we ignore the redemption count
370              # since the code was already redeemed when creating the draft.
371              access_code = (
372                  self.access_code
373                  if (self.access_code and self.access_code.time_valid)
374                  else None
375              )
376              if (self.track and self.track.requires_access_code) and not access_code:
377                  return False
378              if self.submission_type.requires_access_code and not access_code:
379                  return False
380  
381              # We are not missing an access code, so we can just check if we hit the
382              # deadline or can ignore it safely
383              return bool(deadline_open or access_code)
384  
385          if not event.get_feature_flag("speakers_can_edit_submissions"):
386              return False
387  
388          if self.state == SubmissionStates.SUBMITTED:
389              return deadline_open or (
390                  event.active_review_phase
391                  and event.active_review_phase.speakers_can_change_submissions
392              )
393          return self.state in SubmissionStates.accepted_states
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L357–365: if self.state == SubmissionStates.DRAFT"}
  B2["L359–361: except ObjectDoesNotExist: … return True"]
  B3{"L371–376: if (self.track and self.track.requires_access_code) and (no…"}
  B4["L377: return False"]
  B5{"L378: if self.submission_type.requires_access_code and (not acces…"}
  B6["L379: return False"]
  B7["L383: return bool(deadline_open or access_code)"]
  B8{"L385: if not event.get_feature_flag('speakers_can_edit_submission…"}
  B9["L386: return False"]
  B10{"L388: if self.state == SubmissionStates.SUBMITTED"}
  B11["L389: return deadline_open or ("]
  B12["L393: return self.state in SubmissionStates.accepted_states"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B3
  B1 -- Sai --> B8
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 --> EXIT
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> EXIT
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> EXIT
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L365→L371 (Đúng) | U038-WB-04, U038-WB-01, U038-WB-03 |
| 2 | L365→L385 (Sai) | U038-WB-05, U038-WB-02, U038-WB-06 |
| 3 | L376→L377 (Đúng) | U038-WB-03 |
| 4 | L376→L378 (Sai) | U038-WB-04, U038-WB-01 |
| 5 | L378→L379 (Đúng) | U038-WB-04 |
| 6 | L378→L383 (Sai) | U038-WB-01 |
| 7 | L385→L386 (Đúng) | U038-WB-05 |
| 8 | L385→L388 (Sai) | U038-WB-02, U038-WB-06 |
| 9 | L388→L389 (Đúng) | U038-WB-06 |
| 10 | L388→L393 (Sai) | U038-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U038-WB-01 | deadline_delta=datetime.timedelta(days=1); access_code=None; track_requires_code=False; type_requires_code=False | expected=True ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L371 (Đúng); L376→L378 (Sai); L378→L383 (Sai) | Pass |
| U038-WB-02 | state=SubmissionStates.ACCEPTED; speakers_can_edit=True; deadline_delta=datetime.timedelta(days=-1); active_review_phase=None | expected=True ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L385 (Sai); L385→L388 (Sai); L388→L393 (Sai) | Pass |
| U038-WB-03 | deadline_delta=datetime.timedelta(days=1); access_code=namespace(time_valid=False); track_requires_code=True; type_requires_code=False | expected=False ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L371 (Đúng); L376→L377 (Đúng) | Pass |
| U038-WB-04 | deadline_delta=datetime.timedelta(days=1); access_code=None; track_requires_code=False; type_requires_code=True | expected=False ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L371 (Đúng); L376→L378 (Sai); L378→L379 (Đúng) | Pass |
| U038-WB-05 | state=SubmissionStates.SUBMITTED; speakers_can_edit=False; deadline_delta=datetime.timedelta(days=1); active_review_phase=None | expected=False ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L385 (Sai); L385→L386 (Đúng) | Pass |
| U038-WB-06 | state=SubmissionStates.SUBMITTED; speakers_can_edit=True; deadline_delta=datetime.timedelta(days=1); active_review_phase=None | expected=True ¦ assert bool(Submission.editable.func(sub)) is expected | L365→L385 (Sai); L385→L388 (Sai); L388→L389 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U038-WB-01: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_draft_branches[deadline_delta0-None-False-False-True]`
- U038-WB-02: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_non_draft_branches[accepted-True-deadline_delta5-None-True]`
- U038-WB-03: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_draft_branches[deadline_delta3-access_code3-True-False-False]`
- U038-WB-04: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_draft_branches[deadline_delta4-None-False-True-False]`
- U038-WB-05: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_non_draft_branches[submitted-False-deadline_delta0-None-False]`
- U038-WB-06: `Unit/whitebox/test_submission_models_submission_units.py::test_submission_editable_non_draft_branches[submitted-True-deadline_delta1-None-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
