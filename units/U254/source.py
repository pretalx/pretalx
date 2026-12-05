 407 | def set_pending_state(submission, new_state):
 408 |     if new_state == submission.state:
 409 |         raise SubmissionError(
 410 |             "A proposal's pending state cannot be the same as its current state."
 411 |         )
 412 |     previous = submission.pending_state
 413 |     submission.pending_state = new_state
 414 |     submission.save(update_fields=["pending_state"])
 415 |     if (
 416 |         previous in SubmissionStates.accepted_states
 417 |         or new_state in SubmissionStates.accepted_states
 418 |     ):
 419 |         update_talk_slots(submission)
