  72 |     def get_context_data(self, **kwargs):
  73 |         context = super().get_context_data(**kwargs)
  74 |         answers = public_answers_for_speaker(self.speaker)
  75 |         short_answers = []
  76 |         long_answers = []
  77 |         icon_answers = []
  78 |         for answer in answers:
  79 |             if answer.question.variant in QuestionVariant.short_answers:
  80 |                 if answer.question.show_icon:
  81 |                     icon_answers.append(answer)
  82 |                 else:
  83 |                     short_answers.append(answer)
  84 |             else:
  85 |                 long_answers.append(answer)
  86 |         context["short_answers"] = short_answers
  87 |         context["long_answers"] = long_answers
  88 |         context["icon_answers"] = icon_answers
  89 |         context["show_avatar"] = (
  90 |             self.speaker.avatar_url and self.request.event.cfp.request_avatar
  91 |         )
  92 |         context["show_sidebar"] = (
  93 |             context["show_avatar"] or len(short_answers) or len(icon_answers)
  94 |         )
  95 |         context["signed_up_codes"] = signed_up_submission_codes(
  96 |             self.request.event, self.request.user
  97 |         )
  98 |         return context
