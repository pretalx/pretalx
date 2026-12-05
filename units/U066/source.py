  36 | def create_submission(
  37 |     *,
  38 |     submission,
  39 |     user,
  40 |     orga=False,
  41 |     speakers=(),
  42 |     tags=(),
  43 |     invite_addresses=(),
  44 |     send_initial_mails=False,
  45 | ):
  46 |     """Persist a new Submission and apply create-time side effects.
  47 | 
  48 |     ``user`` is the creator (for log attribution); ``orga=True`` marks the
  49 |     creation as an organiser action in the log.
  50 |     ``invite_addresses`` is routed through ``apply_invite_addresses`` (parked
  51 |     for drafts, dispatched as invitations otherwise).
  52 | 
  53 |     Access-code redemption is skipped for DRAFT proposals (they may be
  54 |     abandoned, so the code must remain available); ``submit_draft`` consumes
  55 |     it once the draft becomes real. Likewise the create log is silently
  56 |     dropped by ``Submission.log_action`` while the state is DRAFT, and
  57 |     re-fired by ``submit_draft``.
  58 | 
  59 |     With ``send_initial_mails=True``, schedules the speaker acknowledgment
  60 |     (and optional organiser notification).
  61 | 
  62 |     Creates with a non-DRAFT, non-SUBMITTED initial state (the orga
  63 |     creating an already-accepted talk, say) fire ``before_submission_state_change``
  64 |     first so plugins can veto. Initial DRAFT/SUBMITTED transitions skip the
  65 |     signal, mirroring ``set_submission_state``.
  66 |     """
  67 |     is_speaker_state = submission.state in (
  68 |         SubmissionStates.SUBMITTED,
  69 |         SubmissionStates.DRAFT,
  70 |     )
  71 |     if not is_speaker_state:
  72 |         responses = before_submission_state_change.send_robust(
  73 |             submission.event,
  74 |             submission=submission,
  75 |             new_state=submission.state,
  76 |             user=user,
  77 |         )
  78 |         exceptions = [r[1] for r in responses if isinstance(r[1], SubmissionError)]
  79 |         if exceptions:
  80 |             raise exceptions[0]
  81 |     if submission._state.adding:
  82 |         submission.save()
  83 |     if submission.state != SubmissionStates.DRAFT:
  84 |         submission_state_change.send_robust(
  85 |             submission.event, submission=submission, old_state=None, user=user
  86 |         )
  87 |     update_talk_slots(submission)
  88 |     if tags:
  89 |         submission.tags.set(tags)
  90 |     # Initial speakers are folded into the ``.create`` log entry below;
  91 |     # passing no ``log_user`` to ``add_speaker`` skips its own
  92 |     # ``speakers.add`` log so the audit trail isn't duplicated.
  93 |     for speaker_user in speakers:
  94 |         add_speaker(submission, speaker_user.get_speaker(submission.event))
  95 |     submission.log_action(".create", person=user, orga=orga)
  96 |     if submission.image:
  97 |         submission.process_image("image")
  98 |     if submission.access_code and submission.state != SubmissionStates.DRAFT:
  99 |         redeem_access_code(submission.access_code)
 100 |     apply_invite_addresses(submission, invite_addresses, sender=user)
 101 |     if send_initial_mails:
 102 |         queue_initial_mails(submission, person=user)
 103 |     return submission
