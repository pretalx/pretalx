 190 | def set_submission_state(
 191 |     submission, new_state, *, person=None, orga=False, from_pending=False
 192 | ):
 193 |     """Transition a submission to ``new_state`` and persist.
 194 | 
 195 |     Handles the full lifecycle of a state change, including
 196 |     - ``before_submission_state_change`` veto signal (except for DRAFTs)
 197 |     - data handling, e.g. clearing ``is_featured`` in rejection states
 198 |     - database write
 199 |     - slot reconciliation
 200 |     - logging
 201 |     - state change email generation
 202 |     - ``submission_state_change`` signal
 203 | 
 204 |     When the old state and the new state are the same, none of this applies
 205 |     and only the pending state is cleared.
 206 |     """
 207 |     previous = submission.state
 208 |     if previous == new_state:
 209 |         set_pending_state(submission, None)
 210 |         return
 211 | 
 212 |     is_initial_submit = new_state == SubmissionStates.SUBMITTED and previous in (
 213 |         None,
 214 |         SubmissionStates.DRAFT,
 215 |     )
 216 |     if not is_initial_submit:
 217 |         responses = before_submission_state_change.send_robust(
 218 |             submission.event, submission=submission, new_state=new_state, user=person
 219 |         )
 220 |         exceptions = [r[1] for r in responses if isinstance(r[1], SubmissionError)]
 221 |         if exceptions:
 222 |             raise exceptions[0]
 223 | 
 224 |     submission.state = new_state
 225 |     submission.pending_state = None
 226 |     update_fields = ["state", "pending_state"]
 227 |     if new_state in (
 228 |         SubmissionStates.REJECTED,
 229 |         SubmissionStates.CANCELED,
 230 |         SubmissionStates.WITHDRAWN,
 231 |     ):
 232 |         submission.is_featured = False
 233 |         update_fields.append("is_featured")
 234 | 
 235 |     submission.save(update_fields=update_fields)
 236 |     update_talk_slots(submission)
 237 |     if (
 238 |         previous in SubmissionStates.accepted_states
 239 |         or new_state in SubmissionStates.accepted_states
 240 |     ):
 241 |         transaction.on_commit(
 242 |             lambda: invalidate_unreleased_schedule_changes(submission.event)
 243 |         )
 244 | 
 245 |     if not is_initial_submit:
 246 |         submission.log_action(
 247 |             SubmissionStates.log_actions[new_state],
 248 |             person=person,
 249 |             orga=orga,
 250 |             data={"previous": previous, "from_pending": from_pending},
 251 |         )
 252 |         # Acceptance / rejection generates a decision mail. Un-confirming
 253 |         # (CONFIRMED → ACCEPTED) skips it; the speaker already got that mail.
 254 |         if new_state == SubmissionStates.REJECTED or (
 255 |             new_state == SubmissionStates.ACCEPTED
 256 |             and previous != SubmissionStates.CONFIRMED
 257 |         ):
 258 |             send_state_mail(submission)
 259 | 
 260 |     submission_state_change.send_robust(
 261 |         submission.event,
 262 |         submission=submission,
 263 |         old_state=previous if previous != SubmissionStates.DRAFT else None,
 264 |         user=person,
 265 |     )
