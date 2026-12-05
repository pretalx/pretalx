  53 | def questions_for_user(event, user):
  54 |     """Questions the user can see, with team-access filtering.
  55 | 
  56 |     A reviewer without submission edit perms is treated as a reviewer here
  57 |     regardless of any other perms (e.g. event settings) they may also hold,
  58 |     so they never see questions hidden from reviewers in review/listing views.
  59 |     """
  60 |     restricted_reviewer = (
  61 |         not user.is_anonymous
  62 |         and not user.has_perm("submission.orga_update_submission", event)
  63 |         and is_reviewer(user, event)
  64 |     )
  65 |     if restricted_reviewer and can_view_speaker_names(user, event):
  66 |         queryset = event.questions(manager="all_objects").filter(
  67 |             Q(is_visible_to_reviewers=True) | Q(target=QuestionTarget.REVIEWER),
  68 |             active=True,
  69 |         )
  70 |     elif restricted_reviewer:
  71 |         # Anonymised review phase: reviewers see only public questions
  72 |         queryset = event.questions.filter(is_public=True)
  73 |     elif user.has_perm("submission.update_question", event):
  74 |         # Organisers with edit permissions can see everything
  75 |         queryset = event.questions(manager="all_objects").all()
  76 |     elif user.has_perm("submission.orga_list_question", event):
  77 |         # Other team members can either view all active questions
  78 |         # or only questions open to reviewers
  79 |         queryset = event.questions(manager="all_objects").all()
  80 |     elif user.has_perm("submission.list_question", event):
  81 |         # Anonymous and low-perm users see public questions only
  82 |         queryset = event.questions.filter(is_public=True)
  83 |     else:
  84 |         return event.questions.none()
  85 | 
  86 |     if user.is_anonymous:
  87 |         team_filter = Q(limit_teams__isnull=True)
  88 |     else:
  89 |         team_filter = Q(limit_teams__isnull=True) | Q(limit_teams__in=user.teams.all())
  90 |     return queryset.filter(team_filter).select_related("event", "event__cfp").distinct()
