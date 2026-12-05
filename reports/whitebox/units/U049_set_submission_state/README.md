# U049 · `set_submission_state`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/submission.py`](../../../../src/pretalx/submission/domain/submission.py) dòng 190–265 |
| Độ phức tạp Radon (CC) | 15 |
| CFG | N = 15 nút, E = 21 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 21 − 15 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 5 |
| File test | [`test_submission_domain_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
190  def set_submission_state(
191      submission, new_state, *, person=None, orga=False, from_pending=False
192  ):
193      """Transition a submission to ``new_state`` and persist.
194  
195      Handles the full lifecycle of a state change, including
196      - ``before_submission_state_change`` veto signal (except for DRAFTs)
197      - data handling, e.g. clearing ``is_featured`` in rejection states
198      - database write
199      - slot reconciliation
200      - logging
201      - state change email generation
202      - ``submission_state_change`` signal
203  
204      When the old state and the new state are the same, none of this applies
205      and only the pending state is cleared.
206      """
207      previous = submission.state
208      if previous == new_state:
209          set_pending_state(submission, None)
210          return
211  
212      is_initial_submit = new_state == SubmissionStates.SUBMITTED and previous in (
213          None,
214          SubmissionStates.DRAFT,
215      )
216      if not is_initial_submit:
217          responses = before_submission_state_change.send_robust(
218              submission.event, submission=submission, new_state=new_state, user=person
219          )
220          exceptions = [r[1] for r in responses if isinstance(r[1], SubmissionError)]
221          if exceptions:
222              raise exceptions[0]
223  
224      submission.state = new_state
225      submission.pending_state = None
226      update_fields = ["state", "pending_state"]
227      if new_state in (
228          SubmissionStates.REJECTED,
229          SubmissionStates.CANCELED,
230          SubmissionStates.WITHDRAWN,
231      ):
232          submission.is_featured = False
233          update_fields.append("is_featured")
234  
235      submission.save(update_fields=update_fields)
236      update_talk_slots(submission)
237      if (
238          previous in SubmissionStates.accepted_states
239          or new_state in SubmissionStates.accepted_states
240      ):
241          transaction.on_commit(
242              lambda: invalidate_unreleased_schedule_changes(submission.event)
243          )
244  
245      if not is_initial_submit:
246          submission.log_action(
247              SubmissionStates.log_actions[new_state],
248              person=person,
249              orga=orga,
250              data={"previous": previous, "from_pending": from_pending},
251          )
252          # Acceptance / rejection generates a decision mail. Un-confirming
253          # (CONFIRMED → ACCEPTED) skips it; the speaker already got that mail.
254          if new_state == SubmissionStates.REJECTED or (
255              new_state == SubmissionStates.ACCEPTED
256              and previous != SubmissionStates.CONFIRMED
257          ):
258              send_state_mail(submission)
259  
260      submission_state_change.send_robust(
261          submission.event,
262          submission=submission,
263          old_state=previous if previous != SubmissionStates.DRAFT else None,
264          user=person,
265      )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L207–208: if previous == new_state"}
  B2["L209–210: set_pending_state(submission,… … return"]
  B3{"L212–216: if not is_initial_submit"}
  B4{"L217–221: if exceptions"}
  B5["L222: raise exceptions[0]"]
  B6{"L224–227: if new_state in (SubmissionStates.REJECTED, SubmissionState…"}
  B7["L232–233: submission.is_featured = False … update_fields.append(#quot;is…"]
  B8{"L235–237: if previous in SubmissionStates.accepted_states or new_stat…"}
  B9["L241: transaction.on_commit("]
  B10{"L245: if not is_initial_submit"}
  B11{"L246–254: if new_state == SubmissionStates.REJECTED or (new_state == …"}
  B12["L258: send_state_mail(submission)"]
  B13["L260: submission_state_change.send_robust("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B6
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 -- Đúng --> B11
  B10 -- Sai --> B13
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L208→L209 (Đúng) | U049-WB-03 |
| 2 | L208→L212 (Sai) | U049-WB-02, U049-WB-01, U049-WB-05, U049-WB-04 |
| 3 | L216→L217 (Đúng) | U049-WB-01, U049-WB-05, U049-WB-04 |
| 4 | L216→L224 (Sai) | U049-WB-02 |
| 5 | L221→L222 (Đúng) | U049-WB-04 |
| 6 | L221→L224 (Sai) | U049-WB-01, U049-WB-05 |
| 7 | L227→L232 (Đúng) | U049-WB-01 |
| 8 | L227→L235 (Sai) | U049-WB-02, U049-WB-05 |
| 9 | L237→L241 (Đúng) | U049-WB-01, U049-WB-05 |
| 10 | L237→L245 (Sai) | U049-WB-02 |
| 11 | L245→L246 (Đúng) | U049-WB-01, U049-WB-05 |
| 12 | L245→L260 (Sai) | U049-WB-02 |
| 13 | L254→L258 (Đúng) | U049-WB-01 |
| 14 | L254→L260 (Sai) | U049-WB-05 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U049-WB-01 | previous=SubmissionStates.ACCEPTED; new_state=SubmissionStates.REJECTED | expect_featured_clear=True; expect_on_commit=True; expect_mail=True; expect_log=True ¦ assert sub.state == new_state; assert sub.pending_state is None; assert bool(on_commits) is expect_on_commit; … (+7 assert) | L208→L212 (Sai); L216→L217 (Đúng); L221→L224 (Sai); L227→L232 (Đúng); L237→L241 (Đúng); L245→L246 (Đúng); L254→L258 (Đúng) | Pass |
| U049-WB-02 | previous=SubmissionStates.DRAFT; new_state=SubmissionStates.SUBMITTED | expect_featured_clear=False; expect_on_commit=False; expect_mail=False; expect_log=False ¦ assert sub.state == new_state; assert sub.pending_state is None; assert bool(on_commits) is expect_on_commit; … (+7 assert) | L208→L212 (Sai); L216→L224 (Sai); L227→L235 (Sai); L237→L245 (Sai); L245→L260 (Sai) | Pass |
| U049-WB-03 | Kịch bản dựng trong test: noop when same state | assert pending_calls == [(sub, None)] | L208→L209 (Đúng) | Pass |
| U049-WB-04 | Kịch bản dựng trong test: raises on veto | ném SubmissionError | L208→L212 (Sai); L216→L217 (Đúng); L221→L222 (Đúng) | Pass |
| U049-WB-05 | previous=SubmissionStates.CONFIRMED; new_state=SubmissionStates.ACCEPTED | expect_featured_clear=False; expect_on_commit=True; expect_mail=False; expect_log=True ¦ assert sub.state == new_state; assert sub.pending_state is None; assert bool(on_commits) is expect_on_commit; … (+7 assert) | L208→L212 (Sai); L216→L217 (Đúng); L221→L224 (Sai); L227→L235 (Sai); L237→L241 (Đúng); L245→L246 (Đúng); L254→L260 (Sai) | Pass |

Test tương ứng (pytest node id):

- U049-WB-01: `Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_transitions[accepted-rejected-True-True-True-True]`
- U049-WB-02: `Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_transitions[draft-submitted-False-False-False-False]`
- U049-WB-03: `Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_noop_when_same_state`
- U049-WB-04: `Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_raises_on_veto`
- U049-WB-05: `Unit/whitebox/test_submission_domain_submission_units.py::test_set_submission_state_transitions[confirmed-accepted-False-True-False-True]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
