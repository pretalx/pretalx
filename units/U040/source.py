 114 |     def done(self, request, draft=False, steps=None):
 115 |         code = cfp_session(request).get("code")
 116 |         if (
 117 |             code
 118 |             and request.user.is_authenticated
 119 |             and Submission.all_objects.filter(
 120 |                 event=request.event, code=code, speakers__user=request.user
 121 |             )
 122 |             .exclude(state=SubmissionStates.DRAFT)
 123 |             .exists()
 124 |         ):
 125 |             # Preventing duplicate submissions by going directly to the submission list
 126 |             return redirect(request.event.urls.user_submissions)
 127 | 
 128 |         # We are done, or at least we finished the last step. Time to check results.
 129 |         valid_steps = []
 130 |         steps = steps or request.event.cfp_flow.steps
 131 |         for step in steps:
 132 |             if step.is_applicable(request):
 133 |                 if not step.is_completed(request):
 134 |                     query = {"draft": 1} if draft else None
 135 |                     return redirect(step.get_step_url(request, query=query))
 136 |                 valid_steps.append(step)
 137 | 
 138 |         # We prevent concurrent submissions
 139 |         tmpid = request.resolver_match.kwargs["tmpid"]
 140 |         lock_key = f"cfp_submit:{request.session.session_key}:{tmpid}"
 141 |         if not draft and not cache.add(lock_key, True, timeout=60):
 142 |             return redirect(request.event.urls.user_submissions)
 143 | 
 144 |         # We are done, or at least the data checks out. Time to save results.
 145 |         try:
 146 |             request.event.cfp_flow.steps_dict["user"].done(request)
 147 |             if not draft and (
 148 |                 limit_message := submission_limit_message(request.event, request.user)
 149 |             ):
 150 |                 cache.delete(lock_key)
 151 |                 messages.error(request, limit_message)
 152 |                 draft = True
 153 |             for step in valid_steps:
 154 |                 if step.identifier != "user":
 155 |                     step.done(request, draft=draft)
 156 |         except Exception:
 157 |             cache.delete(lock_key)
 158 |             raise
 159 |         cfp_session(request)["code"] = request.submission.code
 160 | 
 161 |         return redirect(request.event.urls.user_submissions)
