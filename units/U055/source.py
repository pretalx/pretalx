 142 |     @transaction.atomic
 143 |     def post(self, request, *args, **kwargs):
 144 |         total = {"accept": 0, "reject": 0, "error": 0}
 145 |         pending = self.get_pending(request)
 146 |         unmailed_speakers = {}
 147 |         target_states = {
 148 |             "accept": SubmissionStates.ACCEPTED,
 149 |             "reject": SubmissionStates.REJECTED,
 150 |         }
 151 |         for key, value in request.POST.items():
 152 |             if not key.startswith("s-") or value not in target_states:
 153 |                 continue
 154 |             code = key.removeprefix("s-")
 155 |             try:
 156 |                 submission = (
 157 |                     request.event.submissions.filter(state=SubmissionStates.SUBMITTED)
 158 |                     .with_display_data()
 159 |                     .with_sorted_speakers()
 160 |                     .get(code=code)
 161 |                 )
 162 |             except (Submission.DoesNotExist, ValueError):
 163 |                 total["error"] += 1
 164 |                 continue
 165 |             if not request.user.has_perm(
 166 |                 "submission.accept_or_reject_submission", submission
 167 |             ):
 168 |                 total["error"] += 1
 169 |                 continue
 170 |             if pending:
 171 |                 set_pending_state(submission, target_states[value])
 172 |             else:
 173 |                 set_submission_state(
 174 |                     submission, target_states[value], person=request.user, orga=True
 175 |                 )
 176 |                 for speaker in submission.speakers.all():
 177 |                     if not speaker.user_id:
 178 |                         unmailed_speakers.setdefault(speaker.pk, speaker)
 179 |             total[value] += 1
 180 |         if unmailed_speakers:
 181 |             messages.warning(
 182 |                 request,
 183 |                 str(
 184 |                     _(
 185 |                         "The following speakers have no account and were not emailed automatically: {names}"
 186 |                     )
 187 |                 ).format(
 188 |                     names=", ".join(
 189 |                         speaker.get_display_name()
 190 |                         for speaker in unmailed_speakers.values()
 191 |                     )
 192 |                 ),
 193 |             )
 194 |         if total["accept"] or total["reject"]:
 195 |             msg = str(
 196 |                 _(
 197 |                     "Success! {accepted} proposals were accepted, {rejected} proposals were rejected."
 198 |                 )
 199 |             ).format(accepted=total["accept"], rejected=total["reject"])
 200 |             if total["error"]:
 201 |                 msg += " " + str(
 202 |                     _("We were unable to change the state of {count} proposals.")
 203 |                 ).format(count=total["error"])
 204 |             messages.success(request, msg)
 205 |         else:
 206 |             messages.error(
 207 |                 request,
 208 |                 str(
 209 |                     _("We were unable to change the state of all {count} proposals.")
 210 |                 ).format(count=total["error"]),
 211 |             )
 212 |         return super().get(request, *args, **kwargs)
